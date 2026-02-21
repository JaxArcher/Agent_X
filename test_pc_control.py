""" 
Test PC control and safety features 
"""

import json
import os
from src.axc_pc_control import AXCPCController
from src.axc_memory_manager import AXCMemoryManager

def test_pc_control():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing PC Controller...\n")
    
    # Initialize memory needs mocked chromadb handling from Phase 2
    # But since we patched AXCMemoryManager to handle import error, it should be safe.
    memory = AXCMemoryManager(config)
    
    # Initialize PC controller
    config['permissions_path'] = 'config/axc_config_permissions.json'
    pc = AXCPCController(config, memory)
    print("[OK] PC Controller initialized\n")
    
    # Test file permissions
    print("Testing File Permissions:")
    
    # Should be allowed
    # Note: We must ensure axc_projects directory exists or logical check passes
    allowed, reason = pc.check_file_permission('create', 'data/axc_projects/test/file.py')
    assert allowed, f"Should allow file in axc_projects. Reason: {reason}"
    print("[OK] Allows files in axc_projects/")
    
    # Should be blocked
    allowed, reason = pc.check_file_permission('create', '/etc/passwd')
    # Windows path expansion might make /etc/passwd look distinct or absolute
    # But pattern /etc/** matches
    assert not allowed, "Should block system files"
    print("[OK] Blocks system files")
    
    allowed, reason = pc.check_file_permission('create', 'C:\\Windows\\System32\\test.txt')
    assert not allowed, "Should block Windows system files"
    print("[OK] Blocks Windows system files\n")
    
    # Test file operations
    print("Testing File Operations:")
    
    # Create test file
    test_path = 'data/axc_projects/test_file.txt'
    result = pc.execute_file_operation('create', test_path, 'Test content')
    if not result['success']:
        print(f"Failed to create file: {result.get('error')}")
    assert result['success'], "Should create file"
    print(f"[OK] Created test file: {test_path}")
    
    # Read file
    result = pc.execute_file_operation('read', test_path)
    assert result['success'], "Should read file"
    assert result['content'] == 'Test content', "Content should match"
    print("[OK] Read file successfully")
    
    # List directory
    result = pc.execute_file_operation('list', 'data/axc_projects')
    assert result['success'], "Should list directory"
    # Depending on what else is in there
    found = False
    for f in result.get('files', []):
        if 'test_file.txt' in f:
            found = True
            break
    assert found, "Should find test file"
    print("[OK] List directory works")
    
    # Clean up
    result = pc.execute_file_operation('delete', test_path)
    assert result['success'], f"Should delete file. Error: {result.get('error')}"
    print("[OK] Delete file works\n")
    
    # Test terminal permissions
    print("Testing Terminal Permissions:")
    
    # Should be allowed
    allowed, reason = pc.check_terminal_permission('git status')
    assert allowed, f"Should allow git status. Reason: {reason}"
    print("[OK] Allows 'git status'")
    
    allowed, reason = pc.check_terminal_permission('python test.py')
    assert allowed, "Should allow python scripts"
    print("[OK] Allows 'python test.py'")
    
    # Should be blocked
    allowed, reason = pc.check_terminal_permission('rm -rf /')
    assert not allowed, "Should block dangerous commands"
    print("[OK] Blocks 'rm -rf /'")
    
    # Test terminal execution
    print("Testing Terminal Execution:")
    result = pc.execute_terminal_command('echo "Hello World"')
    assert result['success'], "Should execute safe command"
    # Output might have quotes or newline
    assert 'Hello' in result['stdout'], f"Should capture output. Got: {result['stdout']}"
    print("[OK] Executes safe commands")
    
    # Test kill switch
    print("Testing Kill Switch:")
    pc.emergency_stop()
    
    result = pc.execute_file_operation('create', 'data/axc_projects/test.txt', 'content')
    assert not result['success'], "Should block operations when stopped"
    print("[OK] Kill switch blocks operations")
    
    pc.resume_operations()
    result = pc.execute_file_operation('create', 'data/axc_projects/test.txt', 'content')
    assert result['success'], "Should allow operations after resume"
    print("[OK] Resume restores operations")
    
    # Clean up
    pc.execute_file_operation('delete', 'data/axc_projects/test.txt')
    print()
    
    # Test action logging
    print("Testing Action Logging:")
    actions = pc.get_recent_actions(limit=5)
    assert len(actions) > 0, "Should have logged actions"
    print(f"[OK] Logged {len(actions)} recent actions\n")
    
    print("=" * 50)
    print("ALL PC CONTROL TESTS PASSED [OK]")
    print("=" * 50)

if __name__ == "__main__":
    test_pc_control()
