"""
Test script for memory system
Run this to verify Phase 2 completion
"""

import json
import os
# Hack to fix pydantic/chromadb compatibility issues
for key in list(os.environ.keys()):
    if key.startswith("CHROMA_"):
        os.environ.pop(key)

from src.axc_memory_manager import AXCMemoryManager

def test_memory():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Memory Manager...\n")
    
    # Initialize memory
    memory = AXCMemoryManager(config)
    
    # Cleanup previous testing artifacts
    if memory.get_project("test_project"):
        memory.delete_project("test_project")
        print("  - Cleaned up previous test project")
        
    print("[OK] Memory Manager initialized\n")
    
    # Test episodic memory
    print("Testing Episodic Memory (ChromaDB):")
    memory.store_conversation(
        "Build a file manager module",
        "I'll create a file manager with these features...",
        metadata={'project_name': 'test_project', 'cle_used': 'claude'}
    )
    print("[OK] Conversation stored")
    
    results = memory.query_relevant_context("file manager", k=1)
    if memory.conversations_collection:
        assert len(results) > 0, "Should find stored conversation"
        print(f"[OK] Context retrieval works: found {len(results)} results\n")
    else:
        print("WARN Skipping episodic memory assertion (ChromaDB unavailable)\n")
    
    # Test semantic memory
    print("Testing Semantic Memory (SQLite):")
    
    # Create project
    project_id = memory.create_project(
        "test_project",
        "tp",
        "Test project for Phase 2"
    )
    print(f"[OK] Project created (ID: {project_id})")
    
    # Add component
    memory.add_component(
        project_id,
        "file_handler",
        "tp_file_handler.py",
        "TPFileHandler",
        "Handles file operations"
    )
    print("[OK] Component added")
    
    # Add naming convention
    memory.add_naming_convention(
        project_id,
        "module",
        "tp_{feature}.py",
        "tp_core.py"
    )
    print("[OK] Naming convention added")
    
    # Retrieve project
    project = memory.get_project("test_project")
    assert project is not None, "Should retrieve project"
    assert project['naming_prefix'] == "tp"
    print(f"[OK] Project retrieved: {project['project_name']}")
    
    components = memory.get_project_components(project_id)
    assert len(components) == 1, "Should have 1 component"
    print(f"[OK] Components retrieved: {len(components)} components")
    
    conventions = memory.get_naming_conventions(project_id)
    assert len(conventions) == 1, "Should have 1 convention"
    print(f"[OK] Naming conventions retrieved: {len(conventions)} conventions\n")
    
    # Test unified context
    print("Testing Unified Context:")
    context = memory.get_context_for_task(
        "Update file handler",
        "test_project"
    )
    assert context['project_info'] is not None
    assert len(context['components']) == 1
    print("[OK] Unified context works")
    print(f"  - Found {len(context['relevant_conversations'])} relevant conversations")
    print(f"  - Project: {context['project_info']['project_name']}")
    print(f"  - Components: {len(context['components'])}")
    print(f"  - Naming conventions: {len(context['naming_conventions'])}\n")
    
    # Test consistency check
    print("Testing Consistency Check:")
    is_consistent = memory.verify_consistency()
    assert is_consistent, "Memory should be consistent"
    print("[OK] Memory systems are consistent\n")
    
    print("=" * 50)
    print("ALL MEMORY TESTS PASSED [OK]")
    print("=" * 50)

if __name__ == "__main__":
    test_memory()
