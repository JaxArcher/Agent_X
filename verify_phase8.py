
from src.axc_orchestrator import AXCOrchestrator
import os

# Mock config
config = {
    "agent_name": "Test",
    "memory": {"episodic_db_path": "test_data/episodic", "semantic_db_path": "test_data/semantic.db"},
    "llm": {"primary_model": "claude"},
    "voice": {"enabled": False},
    "git": {"auto_commit": False},
    "security": {"allowed_paths": ["."], "command_whitelist": ["pytest", "pylint"]},
    "cle": {"config_path": "dummy_cle_pool.json"}
}

import json
with open("dummy_cle_pool.json", "w") as f:
    json.dump({"available_cles": []}, f)

# Create dummy test file
with open("temp_test.py", "w") as f:
    f.write("def test_dummy(): assert True")

try:
    orch = AXCOrchestrator(config)
    print("Orchestrator initialized")
    
    print("Running tests on temp_test.py...")
    results = orch.run_tests("temp_test.py")
    
    print("Results:", results)
    
    if results['pytest']['success']:
        print("✅ Integration Verified")
    else:
        print("❌ Integration Failed")
        
finally:
    if os.path.exists("temp_test.py"):
        os.remove("temp_test.py")
