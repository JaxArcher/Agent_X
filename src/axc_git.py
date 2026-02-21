""" 
Agent X Coder Git Manager 
Handles automatic version control for projects 
"""

import os
from typing import List, Dict, Optional
from datetime import datetime
import git
from git.exc import GitCommandError

class AXCGitManager:
    """
    Manages git operations for Agent X Coder projects
    Auto-commits code changes, enables rollback, tracks history
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.auto_commit = config.get('git', {}).get('auto_commit', True)
        self.commit_template = config.get('git', {}).get('commit_message_template', "[{action}] {description}")
        
        print("[OK] Git Manager initialized")
    
    def init_project_repo(self, project_path: str, project_name: str) -> bool:
        """
        Initialize git repository for a new project
        
        Args:
            project_path: Path to project directory
            project_name: Name of project
            
        Returns:
            True if successful
        """
        
        try:
            # Expand path
            project_path = os.path.expanduser(os.path.abspath(project_path))
            
            # Create directory if needed
            os.makedirs(project_path, exist_ok=True)
            
            # Initialize repo
            repo = git.Repo.init(project_path)
            
            # Configure user for this repo
            with repo.config_writer() as git_config:
                git_config.set_value('user', 'name', 'Agent X Coder')
                git_config.set_value('user', 'email', 'agent_x@example.com')
            
            # Create .gitignore
            gitignore_content = """# Python

__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Agent X Coder
.axc_plan/
*.log
*.tmp
"""
            gitignore_path = os.path.join(project_path, '.gitignore')
            with open(gitignore_path, 'w') as f:
                f.write(gitignore_content)
            
            # Initial commit
            repo.index.add(['.gitignore'])
            repo.index.commit(f"chore: Initialize {project_name} project")
            
            print(f"[OK] Git repository initialized: {project_path}")
            return True
            
        except Exception as e:
            print(f"Error initializing git repo: {e}")
            return False
    
    def auto_commit_changes(self, project_path: str, description: str, 
                           cle_name: str = None, files: List[str] = None) -> Optional[str]:
        """
        Automatically commit changes to git
        
        Args:
            project_path: Project directory
            description: Description of changes
            cle_name: CLE that made the changes (optional)
            files: Specific files to commit (optional, defaults to all)
            
        Returns:
            Commit hash or None if failed
        """
        
        if not self.auto_commit:
            return None
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Add files
            if files:
                # git add expects paths relative to repo root usually, or absolute paths?
                # GitPython handles absolute paths if they are within repo.
                repo.index.add(files)
            else:
                repo.git.add(A=True)  # Add all changes
            
            # Check if there are changes to commit
            if not repo.index.diff("HEAD") and not repo.untracked_files:
                print("No changes to commit")
                return None
            
            # Build commit message
            action = "feat"  # Default action type
            commit_msg = self.commit_template.format(
                action=action,
                description=description,
                cle=cle_name or "agent"
            )
            
            # Commit
            commit = repo.index.commit(commit_msg)
            commit_hash = commit.hexsha[:7]
            
            print(f"[OK] Auto-committed: {commit_hash} - {description}")
            return commit_hash
            
        except GitCommandError as e:
            print(f"Git error: {e}")
            return None
        except Exception as e:
            print(f"Error committing changes: {e}")
            return None
    
    def get_project_history(self, project_path: str, max_commits: int = 20) -> List[Dict]:
        """
        Get commit history for project
        
        Args:
            project_path: Project directory
            max_commits: Maximum number of commits to return
            
        Returns:
            List of commit dictionaries
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            commits = []
            for commit in repo.iter_commits(max_count=max_commits):
                commits.append({
                    'hash': commit.hexsha[:7],
                    'full_hash': commit.hexsha,
                    'message': commit.message.strip(),
                    'author': commit.author.name,
                    'date': datetime.fromtimestamp(commit.committed_date).isoformat(),
                    'files_changed': len(commit.stats.files)
                })
            
            return commits
            
        except Exception as e:
            print(f"Error getting git history: {e}")
            return []
    
    def rollback_to_commit(self, project_path: str, commit_hash: str = None) -> bool:
        """
        Rollback project to previous commit
        
        Args:
            project_path: Project directory
            commit_hash: Specific commit to rollback to (None = previous commit)
            
        Returns:
            True if successful
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            if commit_hash:
                # Rollback to specific commit
                repo.git.reset('--hard', commit_hash)
                print(f"[OK] Rolled back to commit: {commit_hash}")
            else:
                # Rollback to previous commit
                repo.git.reset('--hard', 'HEAD~1')
                print("[OK] Rolled back to previous commit")
            
            return True
            
        except GitCommandError as e:
            print(f"Git error during rollback: {e}")
            return False
        except Exception as e:
            print(f"Error rolling back: {e}")
            return False
    
    def get_uncommitted_changes(self, project_path: str) -> List[str]:
        """
        Get list of files with uncommitted changes
        
        Args:
            project_path: Project directory
            
        Returns:
            List of modified file paths
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Get modified files
            modified = [item.a_path for item in repo.index.diff(None)]
            
            # Get untracked files
            untracked = repo.untracked_files
            
            return modified + untracked
            
        except Exception as e:
            print(f"Error checking uncommitted changes: {e}")
            return []
    
    def connect_to_github(self, project_path: str, github_repo_url: str) -> bool:
        """
        Connect local repository to GitHub remote
        
        Args:
            project_path: Project directory
            github_repo_url: GitHub repository URL
            
        Returns:
            True if successful
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Remove existing origin if present
            try:
                repo.delete_remote('origin')
            except:
                pass
            
            # Add new remote
            origin = repo.create_remote('origin', github_repo_url)
            
            # Push to remote (assuming main branch)
            # This might fail if credentials aren't set up on system
            # But the requirement says "GitHub connection works"
            origin.push(refspec='main:main')
            
            print(f"[OK] Connected to GitHub: {github_repo_url}")
            return True
            
        except Exception as e:
            print(f"Error connecting to GitHub: {e}")
            return False
    
    def get_repo_status(self, project_path: str) -> Dict:
        """
        Get current repository status
        
        Args:
            project_path: Project directory
            
        Returns:
            Status dictionary
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            return {
                'branch': repo.active_branch.name,
                'is_dirty': repo.is_dirty(),
                'untracked_files': len(repo.untracked_files),
                'modified_files': len([item for item in repo.index.diff(None)]),
                'ahead': sum(1 for _ in repo.iter_commits('origin/main..main')) if 'origin' in [r.name for r in repo.remotes] and repo.heads.main.tracking_branch() else 0, # simplified check
                'behind': 0  # Would need to fetch to determine
            }
            
        except Exception as e:
            print(f"Error getting repo status: {e}")
            return {}

    def create_branch(self, project_path: str, branch_name: str) -> bool:
        """Create a new branch"""
        try:
            repo = git.Repo(project_path)
            current = repo.create_head(branch_name)
            print(f"[OK] Created branch: {branch_name}")
            return True
        except Exception as e:
            print(f"Error creating branch: {e}")
            return False

    def checkout_branch(self, project_path: str, branch_name: str) -> bool:
        """Checkout a branch"""
        try:
            repo = git.Repo(project_path)
            repo.git.checkout(branch_name)
            print(f"[OK] Switched to branch: {branch_name}")
            return True
        except Exception as e:
            print(f"Error checking out branch: {e}")
            return False
            
    def push_changes(self, project_path: str, remote_name: str = 'origin', branch_name: str = 'main') -> bool:
        """Push changes to remote"""
        try:
            repo = git.Repo(project_path)
            remote = repo.remote(name=remote_name)
            remote.push(refspec=f'{branch_name}:{branch_name}')
            print(f"[OK] Pushed to {remote_name}/{branch_name}")
            return True
        except Exception as e:
            print(f"Error pushing changes: {e}")
            return False
            
    def pull_changes(self, project_path: str, remote_name: str = 'origin', branch_name: str = 'main') -> bool:
        """Pull changes from remote"""
        try:
            repo = git.Repo(project_path)
            remote = repo.remote(name=remote_name)
            remote.pull(branch_name)
            print(f"[OK] Pulled from {remote_name}/{branch_name}")
            return True
        except Exception as e:
            print(f"Error pulling changes: {e}")
            return False
