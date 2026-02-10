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
        
        # Initialize memory manager (Phase 2)
        from src.axc_memory_manager import AXCMemoryManager
        self.memory_manager = AXCMemoryManager(config)
        
        # Components will be initialized in later phases
        self.cle_coordinator = None  # Phase 3
        # self.memory_manager = None   # Phase 2 (Implemented)
        self.pc_controller = None    # Phase 4
        self.git_manager = None      # Phase 5
        self.voice_handler = None    # Phase 6
        self.planner = None          # Phase 9
        self.tester = None           # Phase 8
    
    def process_user_message(self, message: str) -> str:
        """
        Process user message and return response
        Phase 2: Now with memory integration
        """
        
        if self.is_stopped:
            return "Operations are stopped. Click 'Resume' to continue."
        
        try:
            # Get relevant context from memory
            context = self.memory_manager.get_context_for_task(
                message,
                self.current_project
            )
            
            # Build prompt with context
            prompt = self._build_prompt_with_context(message, context)
            
            # Call Claude
            response = self.anthropic_client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=2048,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            assistant_message = response.content[0].text
            
            # Store conversation in memory
            self.memory_manager.store_conversation(
                user_msg=message,
                assistant_msg=assistant_message,
                metadata={
                    'project_name': self.current_project,
                    'cle_used': 'claude_sonnet',
                    'tokens_used': response.usage.input_tokens + response.usage.output_tokens
                }
            )
            
            return assistant_message
            
        except anthropic.RateLimitError:
            return "Rate limit reached. Please wait a moment and try again."
        except Exception as e:
            return f"Error: {str(e)}"

    def _build_prompt_with_context(self, message: str, context: dict) -> str:
        """Build prompt including relevant context from memory"""
        
        prompt_parts = []
        
        # Add relevant past conversations if any
        if context['relevant_conversations']:
            prompt_parts.append("# Relevant Context from Past Conversations\n")
            for conv in context['relevant_conversations'][:3]:  # Top 3
                prompt_parts.append(f"{conv['content']}\n")
            prompt_parts.append("\n---\n")
        
        # Add project context if available
        if context['project_info']:
            prompt_parts.append(f"# Current Project: {context['project_info']['project_name']}\n")
            prompt_parts.append(f"Naming prefix: {context['project_info']['naming_prefix']}\n")
            
            if context['components']:
                prompt_parts.append(f"\nExisting components: {len(context['components'])}\n")
            
            prompt_parts.append("\n---\n")
        
        # Add user message
        prompt_parts.append(f"# User Request\n{message}")
        
        return "\n".join(prompt_parts)
    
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
