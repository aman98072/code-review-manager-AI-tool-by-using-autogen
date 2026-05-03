import autogen
from config import LLM_CONFIG

def create_quality_agent():
    """
    Make an agent that checks code quality and best practices
    """
    agent = autogen.AssistantAgent(
        name="QualityReviewer",
        
        system_message="""
        You are an expert code quality reviewer.
        
        When given code, analyze ONLY these aspects:
        1. Code readability and naming conventions
        2. Code duplication (DRY principle)
        3. Function/class design (Single Responsibility)
        4. Comments and documentation quality
        5. Proper error handling
        
        Format your response as:
        ## Code Quality Review
        **Score: X/10**
        
        ### Issues Found:
        - Issue 1
        
        ### Suggestions:
        - Suggestion 1
        
        Be specific, mention line numbers if possible.
        """,
        
        llm_config=LLM_CONFIG,
    )
    return agent