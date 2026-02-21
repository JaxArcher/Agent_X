"""
Test Project Management
"""

import unittest
import os
import shutil
import json
import sqlite3
from src.axc_orchestrator import AXCOrchestrator
from src.axc_naming_enforcer import AXCNamingEnforcer

class TestProjectManagement(unittest.TestCase):
    
    def setUp(self):
        # Create test config and directories
        self.test_dir = "test_data"
        if os.path.exists(self.test_dir):
            def on_rm_error(func, path, exc_info):
                try:
                    os.chmod(path, 0o777)
                    func(path)
                except Exception:
                    pass
            shutil.rmtree(self.test_dir, onerror=on_rm_error)
            
        os.makedirs(self.test_dir, exist_ok=True)
        
        self.db_path = os.path.join(self.test_dir, "test_semantic.db")
        
        self.config = {
            "agent_name": "Test Agent",
            "memory": {
                "episodic_db_path": os.path.join(self.test_dir, "episodic"),
                "semantic_db_path": self.db_path,
                "max_context_items": 5
            },
            "llm": {
                "primary_model": "claude-3-sonnet"
            },
            "cle": {
                "config_path": "config/axc_config_cle_pool.json"
            },
            "git": {
                "auto_commit": False
            },
            "voice": {
                "enabled": False
            },
            "security": {
                "allowed_paths": [os.path.abspath(self.test_dir), os.path.abspath("data")],
                "command_whitelist": ["git*", "echo*"]
            }
        }
        
        self.orchestrator = AXCOrchestrator(self.config)
        
    def tearDown(self):
        # Cleanup
        if os.path.exists(self.test_dir):
            try:
                def on_rm_error(func, path, exc_info):
                    os.chmod(path, 0o777)
                    try:
                        func(path)
                    except Exception:
                        pass
                shutil.rmtree(self.test_dir, onerror=on_rm_error)
            except Exception:
                pass
            
    def test_naming_enforcer(self):
        """Test naming rules logic"""
        try:
            print("\nTesting Naming Enforcer...")
            
            res = self.orchestrator.create_project("Test Project", "Description")
            self.assertTrue(res['success'], f"Project creation failed: {res.get('error')}")
            pid = res['project_id']
            
            enforcer = self.orchestrator.naming_enforcer
            
            # Test Module Name
            valid, msg, suggestion = enforcer.validate_module_name("test_project_login.py", pid)
            self.assertTrue(valid, f"Valid module rejected: {msg}")
            
            valid, msg, suggestion = enforcer.validate_module_name("login.py", pid)
            self.assertFalse(valid, "Invalid module accepted")
            self.assertEqual(suggestion, "test_project_login.py", f"Module suggestion mismatch: {suggestion}")
            
            # Test Class Name
            valid, msg, suggestion = enforcer.validate_class_name("TEST_PROJECTLogin", pid)
            self.assertTrue(valid, f"Valid class rejected: {msg} (sugg: {suggestion})")
            
            valid, msg, suggestion = enforcer.validate_class_name("LoginHandler", pid)
            self.assertFalse(valid, "Invalid class accepted")
            self.assertEqual(suggestion, "TEST_PROJECTLoginHandler", f"Class suggestion mismatch: {suggestion}")
            
        except Exception:
            import traceback
            with open("test_error.log", "w") as f:
                traceback.print_exc(file=f)
            raise
        
    def test_project_creation_and_switching(self):
        """Test full project creation and switching flow"""
        try:
            print("\nTesting Project Creation...")
            
            name = "My New Project"
            desc = "A test project"
            
            # Create
            result = self.orchestrator.create_project(name, desc)
            self.assertTrue(result['success'], f"Creation failed: {result.get('error')}")
            self.assertEqual(result['project_name'], name)
            
            # Verify DB
            projects = self.orchestrator.get_all_projects()
            
            # Should contain at least this one
            found = next((p for p in projects if p['project_name'] == name), None)
            self.assertIsNotNone(found, "Project not found in getAll")
            self.assertEqual(found['description'], desc)
            
            # Verify Files
            path = result['project_path']
            self.assertTrue(os.path.exists(path), f"Path not found: {path}")
            self.assertTrue(os.path.exists(os.path.join(path, "__init__.py")), "__init__.py missing")
            self.assertTrue(os.path.exists(os.path.join(path, ".git")), ".git missing")
            
            # Test Switching
            self.assertTrue(self.orchestrator.change_project(name))
            self.assertEqual(self.orchestrator.current_project, name)
            
            self.assertFalse(self.orchestrator.change_project("Non Existent"))
            
        except Exception:
            import traceback
            with open("test_error_2.log", "w") as f:
                traceback.print_exc(file=f)
            raise

if __name__ == '__main__':
    unittest.main()
