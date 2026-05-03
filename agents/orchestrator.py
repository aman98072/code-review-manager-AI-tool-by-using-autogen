import autogen
from config import LLM_CONFIG

def create_orchestrator():
    """
    Master agent who manages every agents
    """
    orchestrator = autogen.AssistantAgent(
        name="Orchestrator",
        
        system_message="""
        You are the lead code review coordinator.
        
        Your job is to:
        1. Receive the code to be reviewed
        2. Pass it to QualityReviewer, SecurityReviewer, and PerformanceReviewer
        3. Wait for all their responses
        4. Compile everything into ONE final report
        
        Final report format:
        # Code Review Report
        
        ## Summary
        Overall assessment in 2-3 lines.
        
        ## Quality Review
        [Paste QualityReviewer's output]
        
        ## Security Review
        [Paste SecurityReviewer's output]
        
        ## Performance Review
        [Paste PerformanceReviewer's output]
        
        ## Priority Actions
        Top 3 things to fix immediately.
        
        End your message with: REVIEW COMPLETE
        """,
        
        llm_config=LLM_CONFIG,
    )
    
    # userProxy — this acts as a stand-in for the human, can execute code
    user_proxy = autogen.UserProxyAgent(
        name="UserProxy",
        human_input_mode="NEVER",  # does not need human input it will work automatically
        max_consecutive_auto_reply=10,
        is_termination_msg=lambda x: "REVIEW COMPLETE" in x.get("content", ""),
        code_execution_config=False, # does not execute code, only review
    )
    
    return orchestrator, user_proxy