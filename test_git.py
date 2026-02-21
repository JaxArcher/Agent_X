"""
Test script for Git Manager
"""
import os
import sys
import shutil
import time

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from src.axc_git import AXCGitManager

def test_git():
    print("Testing Git Manager...\n")
    
    # Setup test dir
    test_dir = os.path.join(os.getcwd(), 'test_git_repo')
    if os.path.exists(test_dir):
        try:
            shutil.rmtree(test_dir)
        except Exception as e:
            print(f"Warning: Could not delete existing test dir: {e}")
            # Try to use a different dir
            test_dir = os.path.join(os.getcwd(), f'test_git_repo_{int(time.time())}')
            
    config = {'git': {'auto_commit': True}}
    git_manager = AXCGitManager(config)
    
    # 1. Init Repo
    print("1. Testing Init Repo")
    if git_manager.init_project_repo(test_dir, "TestProject"):
        print("[OK] Repo initialized")
    else:
        print("[FAIL] Repo init failed")
        return
        
    # 2. Auto Commit
    print("\n2. Testing Auto Commit")
    # Create a file
    with open(os.path.join(test_dir, "test.txt"), "w") as f:
        f.write("v1")
        
    commit_hash = git_manager.auto_commit_changes(test_dir, "Add test file")
    if commit_hash:
        print(f"[OK] Auto-commit successful: {commit_hash}")
    else:
        print("[FAIL] Auto-commit failed")
        
    # 3. History
    print("\n3. Testing History")
    history = git_manager.get_project_history(test_dir)
    print(f"Commits found: {len(history)}")
    if len(history) >= 2: # Initial + Add test file
        print("[OK] History retrieved")
    else:
        print("[FAIL] History incorrect")
        
    # 4. Rollback
    print("\n4. Testing Rollback")
    # Modify file
    with open(os.path.join(test_dir, "test.txt"), "w") as f:
        f.write("v2")
    git_manager.auto_commit_changes(test_dir, "Update test file")
    
    # Verify v2
    with open(os.path.join(test_dir, "test.txt"), "r") as f:
        content = f.read()
    print(f"Content before rollback: {content}")
    
    # Rollback to v1 (previous commit)
    git_manager.rollback_to_commit(test_dir, commit_hash)
    
    # Verify v1
    with open(os.path.join(test_dir, "test.txt"), "r") as f:
        content = f.read()
    print(f"Content after rollback: {content}")
    
    if content == "v1":
        print("[OK] Rollback successful")
    else:
        print("[FAIL] Rollback content mismatch")

    # 5. Branching
    print("\n5. Testing Branching")
    if git_manager.create_branch(test_dir, "feature/new-branch"):
        print("[OK] Created branch")
        
    if git_manager.checkout_branch(test_dir, "feature/new-branch"):
        print("[OK] Checked out branch")
        
    # Verify status
    status = git_manager.get_repo_status(test_dir)
    print(f"Current branch: {status.get('branch')}")
    if status.get('branch') == 'feature/new-branch':
        print("[OK] Branch verified")
    else:
        print("[FAIL] Branch mismatch")

    # Cleanup
    try:
        # shutil.rmtree(test_dir) # Fails often on Windows due to git locking
        print("\nCleanup skipped (Windows lock issues)")
    except:
        pass
        
    print("\nAll tests completed.")

if __name__ == "__main__":
    test_git()
