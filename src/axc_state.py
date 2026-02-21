"""
Agent X Coder State Definitions
Defines the state schema for the LangGraph state machine
"""

from typing import TypedDict, List, Dict, Optional, Any, Annotated
from dataclasses import dataclass
import operator

# Import CLEResult and QCReview from cle_coordinator
# We need to be careful about circular imports if cle_coordinator imports this
# But cle_coordinator doesn't seem to import anything from here yet.
# To be safe, we might just use Dict for now or move those dataclasses here.
# For now, let's redefine simple types or import if possible.

@dataclass
class AgentState(TypedDict):
    """
    State for the Agent X Coder graph
    """
    # Messages in the conversation
    messages: Annotated[List[Any], operator.add]
    
    # Current project context
    project_context: Dict[str, Any]

    # Task type (general, coding, chat)
    task_type: Optional[str]
    
    # The current user request/task
    current_task: str
    
    # Breakdown of the task into subtasks (if applicable)
    subtasks: List[str]
    
    # Index of current subtask
    current_subtask_index: int
    
    # Result from CLE execution
    cle_result: Optional[Dict[str, Any]]
    
    # QC Reviews received
    qc_reviews: List[Dict[str, Any]]
    
    # Decision from QC (APPROVE, REJECT, NEEDS_REVISION)
    qc_decision: Optional[str]
    
    # Error state
    error: Optional[str]
    
    # Next action to take (determined by planner/router)
    next_step: Optional[str]
    
    # Iteration count for current task (to prevent infinite loops)
    iteration_count: int
