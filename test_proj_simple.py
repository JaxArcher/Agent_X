
import unittest
import os
import shutil
from src.axc_orchestrator import AXCOrchestrator

class TestSimple(unittest.TestCase):
    def setUp(self):
        self.test_dir = "test_data_simple"
        if os.path.exists(self.test_dir):
            try:
                shutil.rmtree(self.test_dir)
            except:
                pass
        os.makedirs(self.test_dir)
        self.config = {
            "agent_name": "Test Agent",
            "memory": {
                "episodic_db_path": os.path.join(self.test_dir, "episodic"),
                "semantic_db_path": os.path.join(self.test_dir, "test.db"),
                "max_context_items": 5
            },
            "llm": {"primary_model": "claude-3-sonnet"},
            "git": {"auto_commit": False},
            "voice": {"enabled": False},
            "security": {
                "allowed_paths": [os.path.abspath(self.test_dir), os.path.abspath("data")],
                "command_whitelist": ["git*", "echo*"]
            }
        }
        self.orchestrator = AXCOrchestrator(self.config)

    def test_create_project(self):
        res = self.orchestrator.create_project("Simple Project", "Desc")
        self.assertTrue(res['success'])
        
        # Test naming
        enforcer = self.orchestrator.naming_enforcer
        pid = res['project_id']
        valid, _, _ = enforcer.validate_module_name("simple_project_login.py", pid)
        self.assertTrue(valid)
        
        valid, _, _ = enforcer.validate_module_name("bad.py", pid)
        self.assertFalse(valid)

if __name__ == '__main__':
    unittest.main()
