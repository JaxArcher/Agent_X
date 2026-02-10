import json
import os
import shutil
import traceback
from src.axc_git import AXCGitManager

try:
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
        
    print("Init config...")
    git_mgr = AXCGitManager(config)
    print("Manager init OK")
    
    path = os.path.abspath('data/axc_projects/debug_git_test')
    
    if os.path.exists(path):
        print(f"Cleaning {path}...")
        try:
            shutil.rmtree(path, ignore_errors=True)
        except Exception as e:
            print(f"Cleanup error: {e}")
            
    print(f"Initializing repo at {path}...")
    success = git_mgr.init_project_repo(path, "Debug")
    
    if success:
        print("Repo init SUCCESS")
    else:
        print("Repo init FAILED")
        
except Exception as e:
    traceback.print_exc()
    print(f"\nCRITICAL ERROR: {e}")
