"""
Agent X Coder Orchestrator
Central brain that coordinates all components
"""

import os
from typing import Optional
from dotenv import load_dotenv
import anthropic

class AXCOrchestrator:
    """
    Main orchestrator for Agent X Coder
    Coordinates CLEs, memory, planning, and execution
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.current_project: Optional[str] = None
        self.is_stopped = False
        
        # Load environment variables
        load_dotenv()
        
        # Ensure required directories exist
        self._ensure_directories()
        
        # Initialize API client (single LLM for now - Phase 1)
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key or "your-key" in api_key or "your_key" in api_key:
            raise ValueError(
                "Please set a valid ANTHROPIC_API_KEY in .env\n"
                "  Copy .env.template to .env and fill in your API keys."
            )
        
        self.anthropic_client = anthropic.Anthropic(api_key=api_key)
        
        # Initialize memory manager (Phase 2)
        from src.axc_memory_manager import AXCMemoryManager
        self.memory_manager = AXCMemoryManager(config)
        
        # Initialize CLE Coordinator (Phase 3)
        from src.axc_cle_coordinator import AXCCLECoordinator, Task
        self.cle_coordinator = AXCCLECoordinator(config)
        
        # Initialize PC controller (Phase 4)
        from src.axc_pc_control import AXCPCController
        self.config['permissions_path'] = 'config/axc_config_permissions.json'
        self.pc_controller = AXCPCController(config, self.memory_manager)
        
        # Initialize git manager (Phase 5)
        from src.axc_git import AXCGitManager
        self.git_manager = AXCGitManager(config)
        
        # Initialize voice handler (Phase 6)
        if config.get('voice', {}).get('enabled', False):
            from src.axc_voice import AXCVoiceHandler
            self.voice_handler = AXCVoiceHandler(config)
            self.voice_handler.on_speech_detected = self.handle_voice_input
        else:
            self.voice_handler = None
            
        # Initialize naming enforcer (Phase 7)
        from src.axc_naming_enforcer import AXCNamingEnforcer
        self.naming_enforcer = AXCNamingEnforcer(self.memory_manager)
            
        # Initialize test runner (Phase 8)
        from src.axc_test_runner import AXCTestRunner
        self.test_runner = AXCTestRunner(config)

        # Initialize planner (Phase 9)
        from src.axc_planner import AXCPlanner
        self.planner = AXCPlanner(config)
        
        # Initialize Graph (Phase 2)
        from src.axc_graph import AXCGraph
        self.graph = AXCGraph(self.memory_manager, self.cle_coordinator)

        self.last_voice_input = None

    def _ensure_directories(self):
        """Create required directories if they don't exist."""
        required_dirs = [
            'data/axc_projects',
            'data/axc_memory',
            'data/axc_logs',
            'templates/planning',
        ]
        for d in required_dirs:
            os.makedirs(d, exist_ok=True)

    def handle_voice_input(self, transcribed_text: str):
        """
        Handle voice input from STT
        Called by voice handler when speech is detected
        """
        # This will be called from GUI via callback
        # For now, just store it for processing
        self.last_voice_input = transcribed_text

    def toggle_voice_listening(self) -> bool:
        """
        Toggle voice listening on/off
        
        Returns:
            True if now listening, False if stopped
        """
        if not self.voice_handler:
            return False
        
        if self.voice_handler.is_listening:
            self.voice_handler.stop_listening()
            return False
        else:
            self.voice_handler.start_listening()
            return True

    def process_user_message(self, message: str, source: str = "text") -> str:
        """
        Process user message using LangGraph state machine
        Phase 2: Full graph integration
        """

        if self.is_stopped:
            return "Operations are stopped. Click 'Resume' to continue."
        
        try:
            # Prepare initial state
            initial_state = {
                "messages": [message],
                "project_context": {},
                "current_task": message,
                "iteration_count": 0
            }
            
            # Invoke graph
            # thread_id is important for checkpointing if we want conversation continuity
            # For now, we can generate a new one or use a fixed one for the session
            # Using session-based thread_id
            config = {"configurable": {"thread_id": "session_1"}}
            
            final_state = self.graph.app.invoke(initial_state, config=config)
            
            # Extract response
            # The 'store_memory' node returns 'messages' list with final response
            response_messages = final_state.get("messages", [])
            if response_messages:
                # If messages is list of objects, get content
                last_msg = response_messages[-1]
                assistant_message = last_msg if isinstance(last_msg, str) else str(last_msg)
            else:
                assistant_message = "Task processed."
                
            # If graph produced CLE result, maybe summarize it?
            if final_state.get("cle_result"):
                # We can rely on 'store_memory' having formatted the message
                pass
            
            if self.voice_handler and source == "voice":
                # Speak response if it came from voice input
                import threading
                threading.Thread(
                    target=self.voice_handler.speak,
                    args=(assistant_message,),
                    daemon=True
                ).start()
            
            return assistant_message
            
        except Exception as e:
            return f"Error executing graph: {str(e)}"


    def _build_prompt_with_context(self, message: str, context: dict) -> str:
        """Build prompt including relevant context from memory"""
        
        prompt_parts = []
        
        # Add relevant past conversations if any
        if context['relevant_conversations']:
            prompt_parts.append("# Relevant Context from Past Conversations\n")
            for conv in context['relevant_conversations'][:3]:  # Top 3
                prompt_parts.append(f"{conv['content']}\n")
            prompt_parts.append("\n---\n")
        
        # Add project context if available
        if context['project_info']:
            prompt_parts.append(f"# Current Project: {context['project_info']['project_name']}\n")
            prompt_parts.append(f"Naming prefix: {context['project_info']['naming_prefix']}\n")
            
            if context['components']:
                prompt_parts.append(f"\nExisting components: {len(context['components'])}\n")
            
            prompt_parts.append("\n---\n")
        
        # Add user message
        prompt_parts.append(f"# User Request\n{message}")
        
        return "\n".join(prompt_parts)

    def execute_coding_task(self, description: str, task_type: str = "general") -> dict:
        """
        Execute a coding task with multi-CLE coordination and QC
        Phase 3: Full CLE coordination with QC reviews
        
        Returns:
            Result dictionary with code, reviews, decision
        """
        
        if not self.current_project:
            return {
                'success': False,
                'error': 'No active project. Create a project first.'
            }
            
        # Get project context from memory
        project = self.memory_manager.get_project(self.current_project)
        if not project:
            return {
                'success': False,
                'error': f'Project {self.current_project} not found'
            }
            
        components = self.memory_manager.get_project_components(project['id'])
        conventions = self.memory_manager.get_naming_conventions(project['id'])
        
        # Build task
        # Need to import Task inside method or make sure it's available? 
        # It's imported in __init__ scope but not module scope usually unless global import.
        # But I imported it inside __init__. Python scoping rules mean it's local to __init__.
        # I should import it at module level or inside this method.
        from src.axc_cle_coordinator import Task

        task = Task(
            description=description,
            requirements="Follow naming conventions and integrate with existing components",
            context="",  # Add relevant context here
            project_path=project['project_path'],
            naming_conventions=conventions,
            existing_components=components,
            task_type=task_type
        )
        
        # Step 1: Select best CLE
        cle = self.cle_coordinator.select_best_cle(task)
        if not cle:
            return {
                'success': False,
                'error': 'No available CLEs'
            }
            
        print(f"Selected {cle['display_name']} for task")
        
        # Step 2: Execute task
        result = self.cle_coordinator.execute_task(cle, task)
        
        if not result.success:
            return {
                'success': False,
                'error': result.error,
                'cle_used': cle['name']
            }
            
        print(f"Generated {len(result.files)} files")
        
        # Step 3: QC Review
        print("Requesting QC reviews...")
        reviews = self.cle_coordinator.request_qc_review(
            result.files,
            cle['name'],
            task
        )
        print(f"Received {len(reviews)} reviews")
        
        # Step 4: Aggregate reviews
        decision, avg_score, concerns = self.cle_coordinator.aggregate_qc_reviews(reviews)
        print(f"QC Decision: {decision} (score: {avg_score:.1f}/10)")
        
        # Step 5: Log performance
        self.memory_manager.log_cle_performance(
            cle_name=cle['name'],
            task_type=task_type,
            success=(decision == "APPROVE"),
            qc_score=int(avg_score),
            project_id=project['id']
        )
        

        
        # Write files to disk and auto-commit
        if result.success and result.files:
            # Write files
            write_result = self.write_code_to_files(
                result.files,
                project['project_path']
            )
            
            if write_result['success']:
                # Auto-commit changes
                commit_hash = self.git_manager.auto_commit_changes(
                    project['project_path'],
                    f"Implement {description}",
                    cle_name=result.cle_used if hasattr(result, 'cle_used') else cle['name'],
                    files=write_result['files_written']
                )
                
                # Add commit info to result
                # We can't easily modify the dict literal above, so let's reconstruct return
                return {
                    'success': True,
                    'files': result.files,
                    'explanation': result.explanation,
                    'dependencies': result.dependencies,
                    'cle_used': cle['name'],
                    'reviews': [
                        {
                            'reviewer': r.reviewer,
                            'score': r.score,
                            'status': r.status,
                            'issues': r.issues
                        }
                        for r in reviews
                    ],
                    'qc_decision': decision,
                    'qc_score': avg_score,
                    'concerns': concerns,
                    'files_written': write_result['files_written'],
                    'commit_hash': commit_hash
                }
            else:
                return {
                    'success': False,
                    'error': f"Failed to write files: {write_result['errors']}",
                    'cle_used': cle['name']
                }

        return {
             'success': False,
             'error': 'No files generated'
        }
    
    def emergency_stop(self):
        """Kill switch - stop all operations"""
        self.is_stopped = True
        
        # Stop PC controller (Phase 4)
        if self.pc_controller:
            self.pc_controller.emergency_stop()
            
        print("[STOP] All operations stopped")
    
    def resume_operations(self):
        """Resume after kill switch"""
        self.is_stopped = False
        
        # Resume PC controller (Phase 4)
        if self.pc_controller:
            self.pc_controller.resume_operations()
            
        print("[RESUME] Operations resumed")
    
    def change_llm(self, llm_name: str):
        """
        Change active LLM
        Phase 1: Only Claude available
        Later phases: Switch between multiple CLEs
        """
        # Will be implemented in Phase 3
        pass
    
    def create_project(self, project_name: str, description: str = "") -> dict:
        """
        Create new project with naming conventions
        
        Returns:
            Result dictionary
        """
        import re
        
        # Generate naming prefix from project name
        # e.g., "AI Assistant" -> "ai_assistant"
        naming_prefix = project_name.lower().replace(' ', '_').replace('-', '_')
        naming_prefix = re.sub(r'[^a-z0-9_]', '', naming_prefix)
        
        try:
            # Create project in memory
            project_id = self.memory_manager.create_project(
                project_name,
                naming_prefix,
                description
            )
            
            project = self.memory_manager.get_project(project_name)
            project_path = project['project_path']
            
            # Ensure path is absolute
            if not os.path.isabs(project_path):
                project_path = os.path.abspath(project_path)
            
            # Create root dir
            if not os.path.exists(project_path):
                os.makedirs(project_path)
            
            # Create __init__.py
            result = self.pc_controller.execute_file_operation(
                'create',
                os.path.join(project_path, '__init__.py'),
                f'"""\n{project_name}\n{description}\n"""\n'
            )
            
            if not result['success']:
                return {
                    'success': False,
                    'error': result['error']
                }
            
            # Initialize git repo
            self.git_manager.init_project_repo(project_path, project_name)
            
            # Add default naming conventions
            conventions = [
                ('module', f'{naming_prefix}_{{feature}}.py', f'{naming_prefix}_core.py'),
                ('class', f'{naming_prefix.upper()}{{Feature}}', f'{naming_prefix.upper()}Handler'),
                ('function', f'{naming_prefix}_{{action}}()', f'{naming_prefix}_process()'),
                ('config', f'{naming_prefix}_config.json', f'{naming_prefix}_config.json'),
            ]
            
            for element_type, pattern, example in conventions:
                self.memory_manager.add_naming_convention(
                    project_id,
                    element_type,
                    pattern,
                    example
                )
            
            # Set as current project
            self.current_project = project_name
            
            return {
                'success': True,
                'project_id': project_id,
                'project_name': project_name,
                'naming_prefix': naming_prefix,
                'project_path': project_path
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    def get_all_projects(self) -> list:
        """Get list of all projects"""
        return self.memory_manager.get_all_projects()

    def change_project(self, project_name: str) -> bool:
        """
        Switch to different project
        """
        project = self.memory_manager.get_project(project_name)
        if project:
            self.current_project = project_name
            return True
        return False
    
    def run_tests(self, target_path: str = None) -> dict:
        """
        Run automated tests and analysis
        
        Args:
            target_path: Optional path to specific test file or directory
            
        Returns:
            Dict with test results and static analysis scores
        """
        
        results = {
            'success': False,
            'pytest': None,
            'pylint': None,
            'import_check': None
        }
        
        print(f"[TEST] Running tests on {target_path or 'all discovered tests'}...")
        
        # 1. Run pytest
        pytest_res = self.test_runner.run_pytest(target_path)
        results['pytest'] = pytest_res
        
        if not pytest_res['success']:
            print(f"[FAIL] Tests failed: {pytest_res.get('summary')}")
        else:
            print(f"[OK] Tests passed: {pytest_res.get('summary')}")
            
        # 2. Run pylint (if target is specific file/dir)
        # If target_path is None, linting everything might be too slow/noisy
        # So maybe default to src/ if None?
        lint_target = target_path if target_path else "src"
        
        print(f"[LINT] Running static analysis on {lint_target}...")
        pylint_res = self.test_runner.run_pylint(lint_target)
        results['pylint'] = pylint_res
        
        score = pylint_res.get('score', 0)
        print(f"[SCORE] Code quality score: {score:.2f}/10")
        
        # 3. Import validation (if specific file)
        if target_path and target_path.endswith('.py'):
            print(f"[IMPORT] Validating imports for {target_path}...")
            import_res = self.test_runner.validate_imports(target_path)
            results['import_check'] = import_res
            if not import_res['success']:
                print(f"[FAIL] Import error: {import_res.get('error')}")
        
        # Overall success: Tests passed + adequate score?
        # For now, just based on tests
        results['success'] = pytest_res['success']
        
        # Log to memory? (Phase 8 enhancement)
        if self.current_project:
            project_id = self.memory_manager.get_project(self.current_project)['id']
            self.memory_manager.log_action(
                action_type='test_run',
                target=target_path or 'project',
                success=results['success'],
                project_id=project_id,
                metadata={
                    'pytest_summary': pytest_res.get('summary'),
                    'pylint_score': score
                }
            )
            
        return results

        return results

    def init_planning(self) -> dict:
        """
        Initialize planning files for the current project
        """
        if not self.current_project:
            return {'success': False, 'error': 'No active project'}
            
        project = self.memory_manager.get_project(self.current_project)
        project_path = project['project_path']
        
        try:
            self.planner.init_planning_files(project_path, self.current_project)
            return {'success': True, 'message': 'Planning files initialized'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def write_code_to_files(self, files: dict, project_path: str) -> dict:
        """
        Write generated code files to disk
        
        Args:
            files: Dictionary of filename -> code
            project_path: Base path for project
            
        Returns:
            Result dictionary
        """
        
        results = {
            'success': True,
            'files_written': [],
            'errors': []
        }
        
        for filename, code in files.items():
            # Sanitize filename to prevent path duplication
            # 1. Normalize slashes
            filename = filename.replace('\\', '/')
            project_path_norm = os.path.normpath(project_path)
            
            # 2. If the LLM returned an absolute path, make it relative to project
            if os.path.isabs(filename):
                try:
                    filename = os.path.relpath(filename, project_path_norm)
                except ValueError:
                    # Different drive on Windows - just use the basename
                    filename = os.path.basename(filename)
            
            # 3. Strip redundant data/axc_projects/... prefix if present
            filename_norm = filename.replace('\\', '/')
            if 'data/axc_projects/' in filename_norm:
                proj_dirname = os.path.basename(project_path_norm)
                if f"/{proj_dirname}/" in filename_norm:
                    filename = filename_norm.split(f"/{proj_dirname}/")[-1]
                elif filename_norm.startswith("data/axc_projects/"):
                    # Strip "data/axc_projects/<project_name>/"
                    parts = filename_norm.split('/', 3)  # ['data','axc_projects','<name>','rest']
                    if len(parts) >= 4:
                        filename = parts[3]
            
            filepath = os.path.join(project_path, filename)
            
            result = self.pc_controller.execute_file_operation(
                'create',
                filepath,
                code
            )
            
            if result['success']:
                results['files_written'].append(filepath)
            else:
                results['success'] = False
                results['errors'].append({
                    'file': filename,
                    'error': result.get('error', 'Unknown error')
                })
        
        return results
