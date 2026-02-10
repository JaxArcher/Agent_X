""" 
Test git integration 
"""

import json
import os
import shutil
from src.axc_git import AXCGitManager

def test_git():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Git Manager...\n")
    
    # Initialize git manager
    git_mgr = AXCGitManager(config)
    print("✓ Git Manager initialized\n")
    
    # Create test project
    test_project_path = 'data/axc_projects/git_test_project'
    test_project_path = os.path.abspath(test_project_path)
    
    # Clean up if exists
    if os.path.exists(test_project_path):
        import time
        import subprocess
        time.sleep(1)
        subprocess.run(f'rmdir /s /q "{test_project_path}"', shell=True)
        time.sleep(1) # Wait for FS sync
    
    print("Testing Repository Initialization:")
    success = git_mgr.init_project_repo(test_project_path, "Git Test Project")
    assert success, "Should initialize repo"
    print(f"✓ Repository initialized: {test_project_path}\n")
    
    # Test creating and committing a file
    print("Testing Auto-Commit:")
    test_file = os.path.join(test_project_path, 'test_file.py')
    with open(test_file, 'w') as f:
        f.write("# Test file\nprint('Hello')\n")
    
    commit_hash = git_mgr.auto_commit_changes(
        test_project_path,
        "Add test file",
        cle_name="test_cle",
        files=['test_file.py']
    )
    assert commit_hash is not None, "Should commit changes"
    print(f"✓ Committed with hash: {commit_hash}\n")
    
    # Test getting history
    print("Testing Commit History:")
    history = git_mgr.get_project_history(test_project_path)
    assert len(history) >= 2, "Should have at least 2 commits (init + test file)"
    print(f"✓ Retrieved {len(history)} commits")
    for commit in history[:3]:
        print(f"  - {commit['hash']}: {commit['message']}")
    print()
    
    # Test checking uncommitted changes
    print("Testing Uncommitted Changes:")
    
    # Create new file without committing
    test_file2 = os.path.join(test_project_path, 'uncommitted.py')
    with open(test_file2, 'w') as f:
        f.write("# Uncommitted\n")
    
    uncommitted = git_mgr.get_uncommitted_changes(test_project_path)
    assert 'uncommitted.py' in uncommitted, "Should detect uncommitted file"
    print(f"✓ Detected {len(uncommitted)} uncommitted changes")
    print(f"  - {uncommitted}\n")
    
    # Test rollback
    print("Testing Rollback:")
    
    # Commit the uncommitted file first
    git_mgr.auto_commit_changes(test_project_path, "Add uncommitted file")
    
    # Verify file exists
    assert os.path.exists(test_file2), "File should exist"
    
    # Rollback to previous (before test_file2)
    success = git_mgr.rollback_to_commit(test_project_path)
    assert success, "Should rollback"
    
    # Verify file is gone
    assert not os.path.exists(test_file2), "File should be removed after rollback"
    print("✓ Rollback successful - file removed\n")
    
    # Test repo status
    print("Testing Repository Status:")
    status = git_mgr.get_repo_status(test_project_path)
    print(f"✓ Status retrieved:")
    print(f"  - Branch: {status.get('branch')}")
    print(f"  - Is dirty: {status.get('is_dirty')}")
    print(f"  - Untracked: {status.get('untracked_files')}")
    print()
    
    print("=" * 50)
    print("ALL GIT TESTS PASSED ✓")
    print("=" * 50)
    
    # Clean up
    print("Cleaning up test project...")
    try:
        def on_rm_error(func, path, exc_info):
            import stat
            try:
                os.chmod(path, stat.S_IWRITE)
            except: pass
            try:
                func(path)
            except: pass
            
        import time
        time.sleep(1)
        shutil.rmtree(test_project_path, onerror=on_rm_error)
    except Exception as e:
        print(f"Cleanup warning (ignored): {e}")

if __name__ == "__main__":
    try:
        test_git()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Test Failed: {e}")
        exit(1)

