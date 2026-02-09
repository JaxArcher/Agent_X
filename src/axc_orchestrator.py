"""
Agent X Coder Orchestrator
Central brain that coordinates all components
"""

import os
from typing import Optional
from dotenv import load_dotenv
import anthropic

class AXCOrchestrator:
    """
    Main orchestrator for Agent X Coder
    Coordinates CLEs, memory, planning, and execution
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.current_project: Optional[str] = None
        self.is_stopped = False
        
        # Load environment variables
        load_dotenv()
        
        # Initialize API client (single LLM for now - Phase 1)
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in .env")
        
        self.anthropic_client = anthropic.Anthropic(api_key=api_key)
        
        # Components will be initialized in later phases
        self.cle_coordinator = None  # Phase 3
        self.memory_manager = None   # Phase 2
        self.pc_controller = None    # Phase 4
        self.git_manager = None      # Phase 5
        self.voice_handler = None    # Phase 6
        self.planner = None          # Phase 9
        self.tester = None           # Phase 8
    
    def process_user_message(self, message: str) -> str:
        """
        Process user message and return response
        For Phase 1: Simple Claude API call
        Later phases: Full orchestration with planning, CLE coordination, etc.
        """
        
        if self.is_stopped:
            return "Operations are stopped. Click 'Resume' to continue."
        
        try:
            # Phase 1: Direct Claude API call
            response = self.anthropic_client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=2048,
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )
            
            return response.content[0].text
            
        except anthropic.RateLimitError:
            return "Rate limit reached. Please wait a moment and try again."
        except Exception as e:
            return f"Error: {str(e)}"
    
    def emergency_stop(self):
        """Kill switch - stop all operations"""
        self.is_stopped = True
        # In later phases: stop all CLEs, voice, etc.
    
    def resume_operations(self):
        """Resume after kill switch"""
        self.is_stopped = False
    
    def change_llm(self, llm_name: str):
        """
        Change active LLM
        Phase 1: Only Claude available
        Later phases: Switch between multiple CLEs
        """
        # Will be implemented in Phase 3
        pass
    
    def change_project(self, project_name: str):
        """
        Switch to different project
        Will be implemented in Phase 7
        """
        self.current_project = project_name
