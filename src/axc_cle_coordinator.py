"""
Agent X Coder CLE Coordinator
Manages multiple cloud LLM API clients and coordinates QC reviews
"""

import os
import json
import re
import subprocess
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import openai
from google import generativeai as genai
from mistralai import Mistral

@dataclass
class Task:
    """Represents a coding task"""
    description: str
    requirements: str
    context: str
    project_path: str
    naming_conventions: Dict
    existing_components: List[Dict]
    task_type: str = "general"

@dataclass
class CLEResult:
    """Result from CLE execution"""
    success: bool
    files: Dict[str, str]  # filename -> code
    explanation: str
    dependencies: List[str]
    raw_response: str
    model_used: str
    error: Optional[str] = None

@dataclass
class QCReview:
    """Quality control review from a CLE"""
    reviewer: str
    score: int  # 1-10
    issues: List[str]
    security_concerns: List[str]
    suggestions: List[str]
    status: str  # APPROVE, NEEDS_REVISION, REJECT

class AXCCLECoordinator:
    """
    Coordinates multiple Cloud Language Environments (CLEs)
    Manages API clients, task assignment, and QC reviews
    """
    
    def __init__(self, config: dict):
        self.config = config
        
        # Load CLE pool configuration
        cle_pool_path = config['cle']['config_path']
        with open(cle_pool_path, 'r') as f:
            self.cle_pool_config = json.load(f)
        
        self.available_cles = self.cle_pool_config['available_cles']
        self.rate_limited_cles = {}  # cle_name -> retry_after_timestamp
        self.active_apis = set()
        
        # Initialize API clients
        self._initialize_api_clients()
        
        print("[OK] CLE Coordinator initialized with {} CLEs (Active APIs: {})".format(
            len(self.available_cles),
            ", ".join(self.active_apis)
        ))
    
    def _initialize_api_clients(self):
        """Initialize all API clients"""
        
        # Claude CLI (Replaces Anthropic API)
        # Always available via WSL if configured on system
        self.active_apis.add("claude_cli")
        
        # OpenAI
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key and not api_key.startswith("sk-your-key"):
            self.openai_client = openai.OpenAI(api_key=api_key)
            self.active_apis.add("openai")
        else:
            self.openai_client = None
            print("[WARNING] OpenAI API key not found")
        
        # Google Gemini
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key and not "your-google" in api_key:
            genai.configure(api_key=api_key)
            self.active_apis.add("google")
        else:
            print("[WARNING] Google API key not found")
        
        # Mistral
        api_key = os.getenv("MISTRAL_API_KEY")
        if api_key and not "your-mistral" in api_key:
            self.mistral_client = Mistral(api_key=api_key)
            self.active_apis.add("mistral")
        else:
            self.mistral_client = None
            print("[WARNING] Mistral API key not found")

        # Zhipu AI (GLM)
        api_key = os.getenv("ZHIPU_API_KEY")
        if api_key and not "your-zhipu" in api_key:
            try:
                from zhipuai import ZhipuAI
                self.zhipu_client = ZhipuAI(api_key=api_key) 
                self.active_apis.add("zhipu")
            except ImportError:
                print("[WARNING] zhipuai package not installed. GLM disabled.")
                self.zhipu_client = None
        else:
            self.zhipu_client = None
            print("[WARNING] Zhipu API key not found")
    
    def select_best_cle(self, task: Task, exclude: List[str] = None) -> Optional[Dict]:
        """
        Select best CLE for task based on specialties and availability
        
        Args:
            task: Task to execute
            exclude: CLEs to exclude (e.g., for QC reviews)
            
        Returns:
            CLE config dict or None if none available
        """
        
        if exclude is None:
            exclude = []
        
        # Filter available CLEs
        candidates = [
            cle for cle in self.available_cles
            if cle['name'] not in exclude 
            and not self._is_rate_limited(cle['name'])
            and cle['api'] in self.active_apis  # Check if API is active
        ]
        
        if not candidates:
            return None
        
        # Score each CLE based on task type
        scores = []
        for cle in candidates:
            score = 0
            
            # Specialty match
            if task.task_type in cle['specialties']:
                score += 10
            
            # Cost efficiency (lower cost = higher score)
            score += (0.02 - float(cle.get('cost_per_1k_tokens', 0.01))) * 100
            
            scores.append((score, cle))
        
        # Sort by score (highest first)
        scores.sort(reverse=True, key=lambda x: x[0])
        
        return scores[0][1]
    
    def _is_rate_limited(self, cle_name: str) -> bool:
        """Check if CLE is currently rate limited"""
        # Simplified for Phase 3 - will track timestamps in production
        return cle_name in self.rate_limited_cles
    
    def execute_task(self, cle: Dict, task: Task) -> CLEResult:
        """Execute task with specific CLE"""
        
        try:
            prompt = self._build_prompt(task, cle)
            
            if cle['api'] == 'claude_cli':
                return self._execute_claude_cli(cle, prompt)
            elif cle['api'] == 'openai':
                return self._execute_openai(cle, prompt)
            elif cle['api'] == 'google':
                return self._execute_google(cle, prompt)
            elif cle['api'] == 'mistral':
                return self._execute_mistral(cle, prompt)
            elif cle['api'] == 'zhipu':
                return self._execute_zhipu(cle, prompt)
            else:
                return CLEResult(False, {}, "", [], "", cle['model'], f"Unknown API: {cle['api']}")
                
        except Exception as e:
            import traceback
            traceback.print_exc()
            return CLEResult(False, {}, "", [], "", cle['model'], str(e))

    def _execute_claude_cli(self, cle: Dict, prompt: str) -> CLEResult:
        """Execute task using Claude CLI via WSL"""
        try:
            # Construct wsl command
            # Pass prompt via stdin to avoid shell argument parsing issues (backticks, etc.)
            cmd = ['wsl', 'claude', '-p']
            
            # Pass --model if the CLE config specifies a valid model string
            # (Claude CLI defaults to latest Sonnet if not specified)
            model_str = cle.get('model', '')
            if model_str and model_str != 'claude-cli':
                cmd.extend(['--model', model_str])
            
            result = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True,
                text=True,
                timeout=300,  # 5 minutes timeout
                encoding='utf-8', 
                errors='replace'
            )
            
            if result.returncode != 0:
                raise Exception(f"Claude CLI Error: {result.stderr}")
                
            response_text = result.stdout
            
            # Parse response
            files, explanation, dependencies = self._parse_llm_response(response_text)
            
            return CLEResult(
                success=True,
                files=files,
                explanation=explanation,
                dependencies=dependencies,
                raw_response=response_text,
                model_used="claude-cli" 
            )
            
        except subprocess.TimeoutExpired:
             return CLEResult(False, {}, "", [], "", cle['model'], "Claude CLI Timeout (300s)")
        except Exception as e:
            return CLEResult(False, {}, "", [], "", cle['model'], str(e))

    def _execute_openai(self, cle: Dict, prompt: str) -> CLEResult:
        """Execute task using OpenAI API"""
        if not self.openai_client:
            return CLEResult(False, {}, "", [], "", cle['model'], "OpenAI client not initialized")
            
        completion = self.openai_client.chat.completions.create(
            model=cle['model'],
            messages=[
                {"role": "system", "content": "You are an expert software engineer."},
                {"role": "user", "content": prompt}
            ]
        )
        
        response_text = completion.choices[0].message.content
        files, explanation, dependencies = self._parse_llm_response(response_text)
        
        return CLEResult(
            success=True,
            files=files,
            explanation=explanation,
            dependencies=dependencies,
            raw_response=response_text,
            model_used=cle['model']
        )

    def _execute_google(self, cle: Dict, prompt: str) -> CLEResult:
        """Execute task using Google Gemini API"""
        model = genai.GenerativeModel(cle['model'])
        response = model.generate_content(prompt)
        
        response_text = response.text
        files, explanation, dependencies = self._parse_llm_response(response_text)
        
        return CLEResult(
            success=True,
            files=files,
            explanation=explanation,
            dependencies=dependencies,
            raw_response=response_text,
            model_used=cle['model']
        )

    def _execute_mistral(self, cle: Dict, prompt: str) -> CLEResult:
        """Execute task using Mistral API"""
        if not self.mistral_client:
             return CLEResult(False, {}, "", [], "", cle['model'], "Mistral client not initialized")
             
        messages = [
            {"role": "user", "content": prompt}
        ]
        
        response = self.mistral_client.chat.complete(
            model=cle['model'],
            messages=messages,
        )
        
        response_text = response.choices[0].message.content
        files, explanation, dependencies = self._parse_llm_response(response_text)
        
        return CLEResult(
            success=True,
            files=files,
            explanation=explanation,
            dependencies=dependencies,
            raw_response=response_text,
            model_used=cle['model']
        )

    def _execute_zhipu(self, cle: Dict, prompt: str) -> CLEResult:
        """Execute task using Zhipu AI (GLM)"""
        if not self.zhipu_client:
             return CLEResult(False, {}, "", [], "", cle['model'], "Zhipu client not initialized")
             
        messages = [
            {"role": "user", "content": prompt}
        ]
        
        try:
            response = self.zhipu_client.chat.completions.create(
                model=cle['model'],
                messages=messages,
            )
            
            response_text = response.choices[0].message.content
            files, explanation, dependencies = self._parse_llm_response(response_text)
            
            return CLEResult(
                success=True,
                files=files,
                explanation=explanation,
                dependencies=dependencies,
                raw_response=response_text,
                model_used=cle['model']
            )
        except Exception as e:
             return CLEResult(False, {}, "", [], "", cle['model'], f"Zhipu API Error: {str(e)}")

    def _build_prompt(self, task: Task, cle: Dict) -> str:
        """Build prompt for LLM"""
        
        # Handle chat tasks differently
        if task.task_type == "chat":
            return f"""You are Agent X Coder, an advanced AI software engineer.
            
Context:
Project Path: {task.project_path}
{task.context}

User Message:
{task.description}

Please provide a helpful, professional response to the user.
If the user asks about the project, use the provided context.
If code examples are needed, provide them in markdown blocks.
"""

        conventions_text = "\n".join([
            f"- {conv['element_type']}: {conv['pattern']} (example: {conv['example']})"
            for conv in task.naming_conventions
        ]) if task.naming_conventions else "(none)"
        
        components_text = "\n".join([
            f"- {comp['component_name']} ({comp['module_path']})"
            for comp in task.existing_components
        ]) if task.existing_components else "(none)"
        
        return f"""# Coding Task
Project Context
Project Path: {task.project_path}
Task Type: {task.task_type}

Task Description
{task.description}

Requirements
{task.requirements}

Additional Context
{task.context}

Existing Components
{components_text}

Naming Conventions (MUST FOLLOW)
{conventions_text}

Expected Output
1. Explanation: Brief explanation of your approach
2. Code: Complete, working code for all necessary files
3. Dependencies: List any new packages needed (pip install)

Format Your Response
For each file, use this format:
python
# File: filename.py
[your code here]
```

Make sure all code is complete, tested, and follows the naming conventions above.
"""

    def _parse_llm_response(self, text: str) -> Tuple[Dict[str, str], str, List[str]]:
        """Parse LLM response to extract files and explanation"""
        files = {}
        explanation = text # Default to full text
        dependencies = []
        
        # Regex to find code blocks with filenames
        # Matches ```python:filename.py ... ``` or ```javascript:/path/to/file.js ... ```
        pattern = r'```[\w\+\-\.]+:([^\n]+)\n(.*?)```'
        matches = re.finditer(pattern, text, re.DOTALL)
        
        code_blocks_content = []
        
        for match in matches:
            filename = match.group(1).strip()
            code = match.group(2)
            files[filename] = code
            code_blocks_content.append(match.group(0))
            
        # Also try standard ```python ... ``` blocks if specific format not found
        if not files:
             pattern_generic = r'```(\w+)\n(.*?)```'
             matches_generic = re.finditer(pattern_generic, text, re.DOTALL)
             for i, match in enumerate(matches_generic):
                 lang = match.group(1)
                 code = match.group(2)
                 # Try to find filename in comment
                 filename_match = re.search(r'#\s*File:\s*([^\n]+)', code)
                 if filename_match:
                     filename = filename_match.group(1).strip()
                     # specific logic for multiple files? 
                 else:
                     filename = f"generated_file_{i}.{lang}" if lang != 'bash' else f"script_{i}.sh"
                 
                 files[filename] = code
                 code_blocks_content.append(match.group(0))

        # Try to extract explanation by removing code blocks
        clean_text = text
        for block in code_blocks_content:
            clean_text = clean_text.replace(block, "")
            
        explanation = clean_text.strip()
        
        return files, explanation, dependencies

    def request_qc_review(self, code_files: Dict[str, str], original_cle: str,
                         task: Task) -> List[QCReview]:
        """
        Send code to 2 other CLEs for quality control review
        """
        # Select 2 different CLEs for review
        reviewers = []
        for cle in self.available_cles:
            if cle['name'] != original_cle and not self._is_rate_limited(cle['name']) and cle['api'] in self.active_apis:
                reviewers.append(cle)
                if len(reviewers) >= 2:
                    break
        
        if len(reviewers) < 2:
            print(f"Warning: Only {len(reviewers)} reviewers available")
            
        # Build review prompt
        review_prompt = self._build_review_prompt(code_files, task)
        
        # Get reviews
        reviews = []
        for reviewer_cle in reviewers:
            try:
                # Execute review
                if reviewer_cle['api'] == "claude_cli":
                    result = self._execute_claude_cli(reviewer_cle, review_prompt)
                    if not result.success:
                        raise Exception(f"Claude CLI execution failed: {result.error}")
                    review_text = result.raw_response
                elif reviewer_cle['api'] == "anthropic":
                    response = self.anthropic_client.messages.create(
                        model=reviewer_cle['model'],
                        max_tokens=2048,
                        messages=[{"role": "user", "content": review_prompt}]
                    )
                    review_text = response.content[0].text
                elif reviewer_cle['api'] == "openai":
                    response = self.openai_client.chat.completions.create(
                        model=reviewer_cle['model'],
                        messages=[
                            {"role": "system", "content": "You are a senior code reviewer."},
                            {"role": "user", "content": review_prompt}
                        ]
                    )
                    review_text = response.choices[0].message.content
                elif reviewer_cle['api'] == "google":
                     model = genai.GenerativeModel(reviewer_cle['model'])
                     response = model.generate_content(review_prompt)
                     review_text = response.text
                elif reviewer_cle['api'] == "mistral":
                     response = self.mistral_client.chat.complete(
                        model=reviewer_cle['model'],
                        messages=[{"role": "user", "content": review_prompt}]
                     )
                     review_text = response.choices[0].message.content
                else:
                    raise ValueError(f"Unknown API: {reviewer_cle['api']}")
                
                # Parse review
                review = self._parse_review(review_text, reviewer_cle['name'])
                reviews.append(review)
            except Exception as e:
                print(f"Error getting review from {reviewer_cle['name']}: {e}")
                
        return reviews

    def _build_review_prompt(self, code_files: Dict[str, str], task: Task) -> str:
        """Build QC review prompt"""
        code_display = "\n\n".join([
            f"# File: {filename}\n```python\n{code}\n```"
            for filename, code in code_files.items()
        ])
        
        return f"""# Code Review Task
Please review the following code that was generated for this task:

Task: {task.description}
Requirements: {task.requirements}

Code to Review:
{code_display}

Review Criteria:
1. Code Quality: Clean, readable, well-structured
2. Security: No vulnerabilities, proper input validation
3. Performance: Efficient algorithms, no obvious bottlenecks
4. Naming Conventions: Follows the project's naming patterns
5. Completeness: Meets all requirements

Your Review Format:
Score: [1-10]
Issues:
[List any issues found]
Security: [Concerns or "None"]
Suggestions: [Improvements]
Status: APPROVE / NEEDS_REVISION / REJECT
"""

    def _parse_review(self, review_text: str, reviewer_name: str) -> QCReview:
        """Parse review response into structured format"""
        review = QCReview(
            reviewer=reviewer_name,
            score=0,
            issues=[],
            security_concerns=[],
            suggestions=[],
            status="NEEDS_REVISION"
        )
        
        # Extract score
        score_match = re.search(r'\*\*Score\*\*:?\s*(\d+)', review_text, re.IGNORECASE)
        if not score_match:
             score_match = re.search(r'Score:?\s*(\d+)', review_text, re.IGNORECASE)

        if score_match:
            review.score = int(score_match.group(1))
            
        # Extract status
        if 'APPROVE' in review_text:
            review.status = 'APPROVE'
        elif 'REJECT' in review_text:
            review.status = 'REJECT'
        
        # Extract issues
        issues_section = re.search(r'\*\*Issues\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL | re.IGNORECASE)
        if not issues_section:
            issues_section = re.search(r'Issues:?(.*?)(?:Security|Suggestions|$)', review_text, re.DOTALL | re.IGNORECASE)
            
        if issues_section:
            issues_text = issues_section.group(1)
            review.issues = re.findall(r'[-*]\s*(.+)', issues_text)
            
        # Extract security concerns
        security_section = re.search(r'\*\*Security\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL | re.IGNORECASE)
        if not security_section:
            security_section = re.search(r'Security:?(.*?)(?:Suggestions|Status|$)', review_text, re.DOTALL | re.IGNORECASE)
            
        if security_section and 'None' not in security_section.group(1):
            review.security_concerns = [security_section.group(1).strip()]
            
        # Extract suggestions
        suggestions_section = re.search(r'\*\*Suggestions\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL | re.IGNORECASE)
        if not suggestions_section:
            suggestions_section = re.search(r'Suggestions:?(.*?)(?:Status|$)', review_text, re.DOTALL | re.IGNORECASE)
            
        if suggestions_section:
            review.suggestions = re.findall(r'[-*]\s*(.+)', suggestions_section.group(1))
            
        return review

    def aggregate_qc_reviews(self, reviews: List[QCReview]) -> Tuple[str, float, List[str]]:
        """
        Aggregate QC reviews into final decision
        Returns:
            (decision, avg_score, concerns)
            decision: "APPROVE", "NEEDS_REVISION", "REJECT"
        """
        if not reviews:
            return ("NEEDS_REVISION", 0, ["No reviews available"])
            
        # Calculate average score
        avg_score = sum(r.score for r in reviews) / len(reviews)
        
        # Collect all concerns
        all_concerns = []
        for review in reviews:
            all_concerns.extend(review.issues)
            all_concerns.extend(review.security_concerns)
            
        # Decision logic
        # Count approvals where status contains APPROVE (handing loose parsing)
        approvals = sum(1 for r in reviews if "APPROVE" in r.status)
        rejections = sum(1 for r in reviews if "REJECT" in r.status)
        
        if rejections >= 1:
            decision = "REJECT"
        elif approvals >= len(reviews) * 0.7:  # 70% approval
            decision = "APPROVE"
        else:
            decision = "NEEDS_REVISION"
            
        return (decision, avg_score, all_concerns)
