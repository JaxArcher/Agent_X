"""
Agent X Coder Test Runner
Manages automated testing and static analysis
"""

import subprocess
import os
import re
import json
from typing import Dict, List, Any, Optional

class AXCTestRunner:
    """
    Executes tests and static analysis tools
    Parses output for consumption by the agent
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.python_cmd = "python" # Could be configured or detected
        
    def run_pytest(self, target_path: str = None) -> Dict[str, Any]:
        """
        Run pytest on a target (directory or file)
        
        Args:
            target_path: Path to test file or directory. If None, runs all discovery.
            
        Returns:
            Dict containing success status, output, and failure details
        """
        
        cmd = [self.python_cmd, "-m", "pytest"]
        
        if target_path:
            cmd.append(target_path)
            
        # Add flags for verbose output and stopping on error? 
        # For now, let's keep it standard but maybe capture stdout
        # We might want --tb=short for easier parsing by LLM
        cmd.append("--tb=short")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False # Don't raise, we want to capture exit code
            )
            
            success = (result.returncode == 0)
            
            return {
                'success': success,
                'exit_code': result.returncode,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'summary': self._parse_pytest_summary(result.stdout)
            }
            
        except Exception as e:
            return {
                'success': False,
                'exit_code': -1,
                'error': str(e),
                'stdout': "",
                'stderr': ""
            }
    
    def run_pylint(self, target_path: str) -> Dict[str, Any]:
        """
        Run pylint on a file or directory
        
        Args:
            target_path: Path to analyze
            
        Returns:
            Dict with score and issues
        """
        
        cmd = [self.python_cmd, "-m", "pylint", target_path]
        
        # Output format? Standard is fine, we can regex parse the score
        # Maybe disable some noisy checks?
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False
            )
            
            # Pylint exit codes are huge bitmasks, not simple 0/1
            # But we mainly care about the output
            
            score = self._parse_pylint_score(result.stdout)
            issues = self._parse_pylint_issues(result.stdout)
            
            return {
                'success': True, # It ran, even if lint errors found
                'score': score,
                'issues': issues,
                'stdout': result.stdout
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'score': 0.0,
                'issues': []
            }
            
    def validate_imports(self, filepath: str) -> Dict[str, Any]:
        """
        Check if file can import its dependencies
        Runs a quick python -c "import ..." check?
        Or just attempts to import the file itself (if it has execution side effects, might be bad)
        Safer: Parse imports and try to import them in isolation.
        
        For simplicity in Phase 8: attempt to run python -m py_compile filepath
        checks syntax at least.
        """
        
        cmd = [self.python_cmd, "-m", "py_compile", filepath]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=False
            )
            
            return {
                'success': (result.returncode == 0),
                'error': result.stderr if result.returncode != 0 else None
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

    def _parse_pytest_summary(self, stdout: str) -> str:
        """Extract the short summary line from pytest output"""
        # Look for "=== ... ===" patterns or standard summary at end
        lines = stdout.strip().split('\n')
        if not lines:
            return "No output"
            
        # Usually last line is like "== 1 failed, 2 passed in 0.12s =="
        last_line = lines[-1]
        if "passed" in last_line or "failed" in last_line:
            return last_line
            
        return "Unknown summary"

    def _parse_pylint_score(self, stdout: str) -> float:
        """Extract Global evaluation score"""
        # Search for: "Your code has been rated at 8.33/10"
        match = re.search(r"Your code has been rated at (-?\d+\.?\d*)/10", stdout)
        if match:
            return float(match.group(1))
        return 0.0

    def _parse_pylint_issues(self, stdout: str) -> List[str]:
        """Extract first few significant issues"""
        # Filter raw output for lines like "msg-id: line:col: msg"
        # Pylint default: "file:line:col: code: msg (symbol)"
        
        issues = []
        for line in stdout.split('\n'):
             if re.match(r".+:\d+:\d+: [A-Z]\d+: .+", line):
                 issues.append(line.strip())
                 if len(issues) >= 10: # Limit to top 10
                     break
        return issues
