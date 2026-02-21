"""
Agent X Coder Graph
Implements the LangGraph state machine for agent execution flow
"""

from typing import Dict, Any, List
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from src.axc_state import AgentState
from src.axc_memory_manager import AXCMemoryManager
from src.axc_cle_coordinator import AXCCLECoordinator, Task

class AXCGraph:
    """
    Manages the LangGraph state machine workflow
    """
    
    def __init__(self, memory_manager: AXCMemoryManager, cle_coordinator: AXCCLECoordinator):
        self.memory_manager = memory_manager
        self.cle_coordinator = cle_coordinator
        self.checkpointer = MemorySaver()
        self.app = self._build_graph()
        
    def _build_graph(self):
        """Build the state graph"""
        workflow = StateGraph(AgentState)
        
        # Define nodes
        workflow.add_node("retrieve_context", self.retrieve_context)
        workflow.add_node("plan_step", self.plan_step)
        workflow.add_node("execute_cle", self.execute_cle)
        workflow.add_node("review_step", self.review_step)
        workflow.add_node("store_memory", self.store_memory)
        
        # Define edges
        workflow.set_entry_point("retrieve_context")
        
        workflow.add_edge("retrieve_context", "plan_step")
        
        # Conditional edge from plan_step
        workflow.add_conditional_edges(
            "plan_step",
            self.route_plan,
            {
                "EXECUTE": "execute_cle",
                "FINISH": "store_memory"
            }
        )
        
        # From execute to review
        workflow.add_edge("execute_cle", "review_step")
        
        # Conditional edge from review
        workflow.add_conditional_edges(
            "review_step",
            self.route_review,
            {
                "APPROVE": "store_memory",
                "NEEDS_REVISION": "execute_cle", # Loop back to execute
                "REJECT": "plan_step" # Go back to planning if rejected
            }
        )
        
        workflow.add_edge("store_memory", END)
        
        return workflow.compile(checkpointer=self.checkpointer)
        
    # --- Nodes ---
    
    def retrieve_context(self, state: AgentState) -> Dict:
        """
        Retrieve relevant context from memory based on latest message
        """
        messages = state.get("messages", [])
        if not messages:
            return {}
            
        last_message = messages[-1]
        user_input = last_message.content if hasattr(last_message, 'content') else str(last_message)
        
        # Get project name from context or extract from message?
        # Ideally passed in state init
        project_context = state.get("project_context", {})
        project_name = project_context.get("project_name")
        
        context = self.memory_manager.get_context_for_task(user_input, project_name)
        
        return {
            "project_context": context,
            "current_task": user_input,
            "iteration_count": 0
        }

    def plan_step(self, state: AgentState) -> Dict:
        """
        Analyze request and decide next step (Simple logic for now)
        """
        task = state.get("current_task", "")
        
        coding_keywords = ["create", "implement", "fix", "refactor", "add", "build", "code"]
        is_coding = any(keyword in task.lower() for keyword in coding_keywords)
        
        if is_coding:
            return {"next_step": "EXECUTE", "task_type": "general"}
        else:
            # Treat as chat instead of finishing immediately
            return {"next_step": "EXECUTE", "task_type": "chat"}

    def execute_cle(self, state: AgentState) -> Dict:
        """
        Execute coding task using CLE Coordinator
        """
        task_desc = state.get("current_task", "")
        project_context = state.get("project_context", {})
        task_type = state.get("task_type", "general")
        
        # Construct Task object
        # Need to safely extract project path etc.
        project_info = project_context.get("project_info", {})
        
        # Allow chat without active project
        project_path = project_info.get("project_path", "") if project_info else ""
             
        task = Task(
            description=task_desc,
            requirements="Follow standards",
            context=str(project_context.get("relevant_conversations", "")),
            project_path=project_path,
            naming_conventions=project_context.get("naming_conventions", []),
            existing_components=project_context.get("components", []),
            task_type=task_type
        )
        
        # Select best CLE
        cle = self.cle_coordinator.select_best_cle(task)
        if not cle:
             return {"error": "No CLE available", "next_step": "FINISH"}
             
        # Execute
        result = self.cle_coordinator.execute_task(cle, task)
        
        # Increment iteration count
        count = state.get("iteration_count", 0) + 1
        
        return {
            "cle_result": {
                "success": result.success,
                "files": result.files,
                "explanation": result.explanation,
                "cle_used": cle['name']
            },
            "iteration_count": count
        }

    def review_step(self, state: AgentState) -> Dict:
        """
        Request QC review
        """
        cle_result = state.get("cle_result", {})
        task_type = state.get("task_type", "general")

        # Skip review for chat
        if task_type == "chat":
            return {"qc_decision": "APPROVE"}

        if not cle_result.get("success"):
            return {
                "qc_decision": "REJECT", 
                "error": cle_result.get("error", "Execution failed")
            }
            
        task_desc = state.get("current_task", "")
        project_context = state.get("project_context", {})
        project_info = project_context.get("project_info", {})
        
        # Reconstruct Task object for review context
        task = Task(
            description=task_desc,
            requirements="Follow standards",
            context="",
            project_path=project_info.get("project_path", ""),
            naming_conventions=project_context.get("naming_conventions", []),
            existing_components=project_context.get("components", []),
            task_type="general"
        )
        
        reviews = self.cle_coordinator.request_qc_review(
            cle_result.get("files", {}),
            cle_result.get("cle_used", ""),
            task
        )
        
        decision, score, concerns = self.cle_coordinator.aggregate_qc_reviews(reviews)
        
        # Check iteration limit
        if state.get("iteration_count", 0) >= 3:
            # Force approve or reject if too many retries?
            # For safety, let's stop retrying
            if decision == "NEEDS_REVISION":
                decision = "APPROVE" # Accept with warning? Or REJECT?
                # Let's say we accept but log concerns
        
        return {
            "qc_reviews": [
                {"reviewer": r.reviewer, "score": r.score, "status": r.status} 
                for r in reviews
            ],
            "qc_decision": decision
        }

    def store_memory(self, state: AgentState) -> Dict:
        """
        Store result in memory
        """
        # Formulate response message based on result
        cle_result = state.get("cle_result", {})
        decision = state.get("qc_decision")
        task_type = state.get("task_type", "general")
        
        if cle_result:
            if task_type == "chat":
                msg = cle_result.get("explanation", "No response generated.")
            elif decision == "APPROVE":
                msg = f"Task completed successfully. Generated {len(cle_result.get('files', {}))} files.\n\n{cle_result.get('explanation', '')}"
            else:
                msg = f"Task failed or rejected. Decision: {decision}"
        else:
            msg = "Processed request."
            
        # Actual storage could happen here or be delegated to caller
        # For now return the final message
        
        return {"messages": [msg]}

    # --- Routers ---
    
    def route_plan(self, state: AgentState) -> str:
        return state.get("next_step", "FINISH")
        
    def route_review(self, state: AgentState) -> str:
        return state.get("qc_decision", "REJECT")
