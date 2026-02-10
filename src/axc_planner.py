"""
Agent X Coder Planner
Manages project functionality planning using the "Planning-with-Files" methodology.
"""

import os
import shutil
from typing import Dict, List, Optional
from datetime import datetime

class AXCPlanner:
    """
    Manages planning artifacts for a project:
    - task_plan.md: The checklist of work
    - findings.md: Research notes and decisions
    - progress.md: Log of actions taken
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.templates_dir = os.path.join(os.getcwd(), 'templates', 'planning')
        
    def init_planning_files(self, project_path: str, project_name: str) -> bool:
        """
        Initialize .axc_plan directory and files in the project
        """
        plan_dir = os.path.join(project_path, '.axc_plan')
        if not os.path.exists(plan_dir):
            os.makedirs(plan_dir)
            
        # Create files from templates or defaults request
        self._create_task_plan(plan_dir, project_name)
        self._create_findings(plan_dir, project_name)
        self._create_progress(plan_dir, project_name)
        
        return True
        
    def _create_task_plan(self, plan_dir: str, project_name: str):
        """Create initial task_plan.md"""
        target = os.path.join(plan_dir, 'task_plan.md')
        if not os.path.exists(target):
            # Try to load from template
            template_path = os.path.join(self.templates_dir, 'task_plan_template.md')
            if os.path.exists(template_path):
                with open(template_path, 'r') as f:
                    content = f.read()
                content = content.replace('{PROJECT_NAME}', project_name)
            else:
                # Fallback default
                content = f"# Task Plan - {project_name}\n\n- [ ] Initialize project\n"
                
            with open(target, 'w') as f:
                f.write(content)

    def _create_findings(self, plan_dir: str, project_name: str):
        """Create initial findings.md"""
        target = os.path.join(plan_dir, 'findings.md')
        if not os.path.exists(target):
            content = f"# Findings & Decisions - {project_name}\n\n## Research\n\n## Decisions\n"
            with open(target, 'w') as f:
                f.write(content)

    def _create_progress(self, plan_dir: str, project_name: str):
        """Create initial progress.md"""
        target = os.path.join(plan_dir, 'progress.md')
        if not os.path.exists(target):
            date = datetime.now().strftime("%Y-%m-%d")
            content = f"# Progress Log - {project_name}\n\n**Started:** {date}\n\n## Log\n"
            with open(target, 'w') as f:
                f.write(content)

    def update_progress(self, project_path: str, message: str):
        """Append entry to progress.md"""
        target = os.path.join(project_path, '.axc_plan', 'progress.md')
        if os.path.exists(target):
            timestamp = datetime.now().strftime("%H:%M:%S")
            entry = f"\n- **{timestamp}**: {message}"
            with open(target, 'a') as f:
                f.write(entry)

    def get_plan_status(self, project_path: str) -> str:
        """Read and return task plan content"""
        target = os.path.join(project_path, '.axc_plan', 'task_plan.md')
        if os.path.exists(target):
            with open(target, 'r') as f:
                return f.read()
        return "No plan found."
