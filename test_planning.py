"""
Test Planning Integration (Phase 9)
"""

import unittest
import os
import shutil
from src.axc_planner import AXCPlanner

class TestPlanning(unittest.TestCase):
    
    def setUp(self):
        self.test_dir = "test_data_planning"
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
        os.makedirs(self.test_dir)
        
        self.config = {}
        self.planner = AXCPlanner(self.config)
        self.project_path = os.path.join(self.test_dir, "MyProject")
        os.makedirs(self.project_path)
        
    def tearDown(self):
        if os.path.exists(self.test_dir):
            try:
                shutil.rmtree(self.test_dir)
            except:
                pass
            
    def test_init_planning_files(self):
        """Test initialization of planning files"""
        res = self.planner.init_planning_files(self.project_path, "MyProject")
        self.assertTrue(res)
        
        plan_dir = os.path.join(self.project_path, '.axc_plan')
        self.assertTrue(os.path.exists(plan_dir))
        self.assertTrue(os.path.exists(os.path.join(plan_dir, 'task_plan.md')))
        self.assertTrue(os.path.exists(os.path.join(plan_dir, 'findings.md')))
        self.assertTrue(os.path.exists(os.path.join(plan_dir, 'progress.md')))
        
        # Check content
        with open(os.path.join(plan_dir, 'task_plan.md'), 'r') as f:
            content = f.read()
            self.assertIn("MyProject", content)
            
    def test_update_progress(self):
        """Test updating progress log"""
        self.planner.init_planning_files(self.project_path, "MyProject")
        self.planner.update_progress(self.project_path, "Action 1")
        
        target = os.path.join(self.project_path, '.axc_plan', 'progress.md')
        with open(target, 'r') as f:
            content = f.read()
            self.assertIn("Action 1", content)
            
    def test_get_status(self):
        """Test reading status"""
        self.planner.init_planning_files(self.project_path, "MyProject")
        status = self.planner.get_plan_status(self.project_path)
        self.assertIn("MyProject", status)

if __name__ == '__main__':
    unittest.main()
