"""
Integration Test Suite
Combines unit tests and runs a full end-to-end scenario
"""
import unittest
import os
import sys
import shutil
import time
from io import StringIO
from unittest.mock import patch

# Add src to path
sys.path.append(os.getcwd())

from src.axc_orchestrator import AXCOrchestrator

# Import existing tests
import test_project_management
# test_cle_coordination is a script, so we import it carefully
import test_cle_coordination

class TestIntegrationResult:
    def __init__(self):
        self.results = {}

    def add_result(self, name, success, details=""):
        self.results[name] = {"success": success, "details": details}
        status = "PASS" if success else "FAIL"
        print(f"[{status}] {name}")
        if details:
            print(f"  {details}")

def run_unit_tests(tracker):
    print("\n=== Running Unit Tests ===")
    
    # 1. Project Management Tests
    print("\n>> Running test_project_management.py...")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(test_project_management)
    runner = unittest.TextTestRunner(verbosity=1)
    result = runner.run(suite)
    tracker.add_result(
        "test_project_management", 
        result.wasSuccessful(), 
        f"Ran {result.testsRun} tests, {len(result.errors)} errors, {len(result.failures)} failures"
    )

    # 2. CLE Coordination Tests
    print("\n>> Running test_cle_coordination.py...")
    try:
        # Capture stdout to avoid clutter if needed, or just let it print
        # ensuring it doesn't exit
        test_cle_coordination.test_cle_coordination()
        tracker.add_result("test_cle_coordination", True)
    except Exception as e:
        tracker.add_result("test_cle_coordination", False, str(e))

def run_e2e_scenario(tracker):
    print("\n=== Running End-to-End Scenario ===")
    
    test_dir = "test_data_integration"
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir, ignore_errors=True)
    os.makedirs(test_dir, exist_ok=True)

    config = {
        "agent_name": "Integration Agent",
        "memory": {
            "episodic_db_path": os.path.join(test_dir, "episodic"),
            "semantic_db_path": os.path.join(test_dir, "semantic.db"),
            "max_context_items": 5
        },
        "cle": {
             "config_path": "config/axc_config_cle_pool.json"
        },
        "llm": {
            "primary_model": "claude-3-sonnet"
        },
        "git": {
            "auto_commit": True 
        },
        "voice": {
            "enabled": False
        },
        "security": {
            "allowed_paths": [os.path.abspath(test_dir), os.path.abspath("data")],
            "command_whitelist": ["git*", "echo*", "wsl*"]
        }
    }

    try:
        # Initialize Orchestrator
        # Mock ANTHROPIC_API_KEY check if needed, or rely on env
        if not os.getenv("ANTHROPIC_API_KEY"):
             os.environ["ANTHROPIC_API_KEY"] = "dummy_key_for_init"
             
        orchestrator = AXCOrchestrator(config)
        tracker.add_result("Orchestrator Init", True)

        # 1. Create Project
        proj_name = "Integration Project"
        res = orchestrator.create_project(proj_name, "E2E Test Project")
        
        if not res['success']:
            tracker.add_result("Create Project", False, res.get('error'))
            return
            
        tracker.add_result("Create Project", True, f"Created at {res['project_path']}")
        project_path = res['project_path']

        # 2. Init Planning
        res = orchestrator.init_planning()
        if not res['success']:
            tracker.add_result("Init Planning", False, res.get('error'))
        else:
            # Verify task_plan.md exists
            plan_path = os.path.join(project_path, "task_plan.md")
            if os.path.exists(plan_path):
                tracker.add_result("Init Planning", True, "task_plan.md created")
            else:
                tracker.add_result("Init Planning", False, "task_plan.md missing")

        # 3. Execute Task (Claude CLI)
        task_desc = "Create a python script named 'hello_integration.py' that prints 'Integration Success'"
        print(f"\nExecuting Task: {task_desc}")
        
        # We need to simulate the loop or just call execute_coding_task
        task_res = orchestrator.execute_coding_task(task_desc)
        
        if task_res['success']:
            # Verify File Creation
            expected_file = os.path.join(project_path, "hello_integration.py")
            # Also check for naming convention enforcement, might be named integration_project_hello.py
            # The conventions in orchestrator.create_project:
            # ('module', f'{naming_prefix}_{{feature}}.py', ...)
            # naming_prefix for "Integration Project" -> "integration_project"
            # So naming enforcer might suggest `integration_project_hello_integration.py` 
            # or `integration_project_core.py` depending on how strict.
            # But execute_coding_task calls naming enforcer?
            # Actually AXCCLECoordinator naming_conventions are passed to LLM.
            # Let's check what file was actually written.
            
            written_files = task_res['files_written']
            if written_files:
                tracker.add_result("Execute Task", True, f"Generated: {written_files}")
                
                # Verify content
                with open(written_files[0], 'r') as f:
                    content = f.read()
                    print(f"File Content:\n{content}")
                    if "Integration Success" in content:
                        tracker.add_result("Verify File Content", True)
                    else:
                        tracker.add_result("Verify File Content", False, "Expected string not found")
            else:
                tracker.add_result("Execute Task", False, "Success reported but no files written")

            # 4. Verify Git Commit
            commit_hash = task_res.get('commit_hash')
            if commit_hash:
                 tracker.add_result("Git Commit", True, f"Hash: {commit_hash}")
                 # Double check history
                 history = orchestrator.git_manager.get_history(project_path, limit=1)
                 if history and history[0]['hash'].startswith(commit_hash[:7]):
                     tracker.add_result("Verify Git History", True)
                 else:
                     tracker.add_result("Verify Git History", False, "Commit not found in history")
            else:
                 tracker.add_result("Git Commit", False, "No commit hash returned")
                 
        else:
            tracker.add_result("Execute Task", False, task_res.get('error'))

    except Exception as e:
        import traceback
        traceback.print_exc()
        tracker.add_result("E2E Scenario Crash", False, str(e))
    finally:
        # Cleanup
        # shutil.rmtree(test_dir, ignore_errors=True)
        pass

def main():
    print("========================================")
    print("      AGENT X CODER INTEGRATION TEST    ")
    print("========================================")
    
    tracker = TestIntegrationResult()
    
    run_unit_tests(tracker)
    run_e2e_scenario(tracker)
    
    print("\n========================================")
    print("           TEST SUMMARY                 ")
    print("========================================")
    
    all_pass = True
    for name, res in tracker.results.items():
        status = "PASS" if res['success'] else "FAIL"
        print(f"[{status}] {name}")
        if not res['success']:
            all_pass = False
            
    print("========================================")
    
    if all_pass:
        print("Integration Test: SUCCESS")
        sys.exit(0)
    else:
        print("Integration Test: FAILURE")
        sys.exit(1)

if __name__ == "__main__":
    main()
