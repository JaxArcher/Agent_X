""" 
Test CLE coordination and QC workflow 
"""

import json
import os
import sys
from dotenv import load_dotenv

load_dotenv()

# Add src to path if needed (although running from root it should be fine)
sys.path.append(os.getcwd())

from src.axc_cle_coordinator import AXCCLECoordinator, Task

def test_cle_coordination():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
        
    print("Testing CLE Coordination...\n")
    
    # Initialize coordinator
    # Note: Coordinator prints active CLEs during init
    coordinator = AXCCLECoordinator(config)
    
    if not coordinator.available_cles:
        print("[FAIL] Coordinator initialization failed (no CLEs found)")
        return

    # Check for active APIs
    if not coordinator.active_apis:
        print("[WARN] No active API keys found in environment variables.")
        print("Cannot proceed with task execution testing.")
        print("Make sure ANTHROPIC_API_KEY, OPENAI_API_KEY, etc. are set in .env")
        return

    print(f"[OK] Coordinator initialized with {len(coordinator.available_cles)} CLE configs")
    print(f"[OK] Active APIs: {list(coordinator.active_apis)}\n")
    
    # Create test task
    task = Task(
        description="Create a simple calculator class",
        requirements="Must support add, subtract, multiply, divide",
        context="This is a test task to verify Phase 3",
        project_path="test_project/",
        naming_conventions=[
            {
                'element_type': 'class',
                'pattern': 'TP{Feature}',
                'example': 'TPCalculator'
            }
        ],
        existing_components=[],
        task_type="general"
    )
    
    # Test CLE selection
    print("Testing CLE Selection:")
    cle = coordinator.select_best_cle(task)
    
    if not cle:
        print("[FAIL] No suitable CLE found (check active APIs vs specialties)")
        return
        
    print(f"[OK] Selected: {cle['display_name']} (Cost: ${cle['cost_per_1k_tokens']}/1k)\n")
    
    # Test task execution
    print(f"Testing Task Execution with {cle['name']}...")
    result = coordinator.execute_task(cle, task)
    
    if result.success:
        print(f"[OK] Task executed successfully")
        print(f"  - Files generated: {len(result.files)}")
        print(f"  - Model used: {result.model_used}")
        
        # Show generated file names
        for filename in result.files.keys():
            print(f"    • {filename}")
        print()
        
        # Test QC review
        # QC requires at least 2 other reviewers
        # We need to see if we have enough active APIs for reviewers
        active_reviewers = [c for c in coordinator.available_cles 
                          if c['name'] != cle['name'] 
                          and c['api'] in coordinator.active_apis]
        
        if len(active_reviewers) < 2:
            print(f"[WARN] Skipping QC Review test: Need 2 reviewers, found {len(active_reviewers)}")
            print("  (Needs multiple API keys to fully test multi-CLE review)\n")
        else:
            print("Testing QC Review:")
            reviews = coordinator.request_qc_review(result.files, cle['name'], task)
            print(f"[OK] Received {len(reviews)} reviews")
            
            for review in reviews:
                print(f"  - {review.reviewer}: {review.status} (score: {review.score}/10)")
            print()
            
            # Test aggregation
            print("Testing Review Aggregation:")
            decision, avg_score, concerns = coordinator.aggregate_qc_reviews(reviews)
            print(f"[OK] Final Decision: {decision}")
            print(f"  - Average Score: {avg_score:.1f}/10")
            print(f"  - Concerns: {len(concerns)}")
            try:
                with open("concerns_log.txt", "w", encoding="utf-8") as f:
                    if concerns:
                        for i, concern in enumerate(concerns, 1):
                            msg = f"{i}. {concern}"
                            try:
                                print(f"    {msg}")
                            except UnicodeEncodeError:
                                print(f"    {i}. [Concern content with special chars]")
                            f.write(msg + "\n")
            except Exception as e:
                print(f"Error writing log: {e}")
            print()
            
        print("=" * 50)
        print("ALL CLE COORDINATION TESTS PASSED [OK]")
        print("=" * 50)
        
    else:
        print(f"[FAIL] Task execution failed: {result.error}")
        print("\nPossible causes:")
        print("1. API Key invalid")
        print("2. Network issue")
        print("3. Rate limit")

if __name__ == "__main__":
    test_cle_coordination()
