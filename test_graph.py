"""
Test script for LangGraph integration
"""
import os
import sys
import json
from unittest.mock import MagicMock

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from src.axc_graph import AXCGraph
from src.axc_state import AgentState
from src.axc_cle_coordinator import Task, CLEResult, QCReview

def test_graph_flow():
    print("Testing AXCGraph Flow...\n")
    
    # Mock dependencies
    mock_memory = MagicMock()
    mock_memory.get_context_for_task.return_value = {
        "project_info": {"project_path": "/tmp/test", "project_name": "test_proj"},
        "relevant_conversations": []
    }
    
    mock_cle = MagicMock()
    # Mock select_best_cle
    mock_cle.select_best_cle.return_value = {"name": "mock_cle", "model": "gpt-4"}
    
    # Mock execute_task
    mock_cle.execute_task.return_value = CLEResult(
        success=True,
        files={"test.py": "print('hello')"},
        explanation="Created test file",
        dependencies=[],
        raw_response="",
        model_used="mock_model"
    )
    
    # Mock reviews
    mock_cle.request_qc_review.return_value = [
        QCReview("rev1", 9, [], [], [], "APPROVE"),
        QCReview("rev2", 8, [], [], [], "APPROVE")
    ]
    mock_cle.aggregate_qc_reviews.return_value = ("APPROVE", 8.5, [])
    
    # Initialize Graph
    graph = AXCGraph(mock_memory, mock_cle)
    print("[OK] Graph initialized")
    
    # Test 1: Simple Question (should bypass execution)
    print("\nTest 1: Simple Question")
    initial_state = {
        "messages": ["What is the capital of France?"],
        "project_context": {},
        "current_task": "What is the capital of France?", # Graph extracts this from context/message usually
        "iteration_count": 0
    }
    
    # We need to manually inject "current_task" logic if prompt is just message
    # In orchestrator we pass message as current_task.
    
    result = graph.app.invoke(initial_state, config={"configurable": {"thread_id": "test_1"}})
    
    print(f"Final messages: {result.get('messages')}")
    # Plan step should have routed to FINISH directly
    # Check if 'cle_result' is present (should not be)
    if not result.get("cle_result"):
        print("[OK] Simple question bypassed execution")
    else:
        print("[FAIL] Simple question triggered execution")
        
    # Test 2: Coding Task
    print("\nTest 2: Coding Task")
    initial_state = {
        "messages": ["Create a python script that prints hello world"],
        "project_context": {},
        "current_task": "Create a python script that prints hello world",
        "iteration_count": 0
    }
    
    result = graph.app.invoke(initial_state, config={"configurable": {"thread_id": "test_2"}})
    
    if result.get("cle_result"):
        print("[OK] Coding task triggered execution")
        print(f"Files generated: {result['cle_result']['files'].keys()}")
        print(f"QC Decision: {result.get('qc_decision')}")
    else:
        print("[FAIL] Coding task did not trigger execution")
        
    print("\nAll tests completed.")

if __name__ == "__main__":
    test_graph_flow()
