import autogen
from config import LLM_CONFIG

def create_performance_agent():
    """
    Make an agent that checks for performance issues and optimization opportunities
    """
    agent = autogen.AssistantAgent(
        name="PerformanceReviewer",
        
        system_message="""
        You are a performance optimization expert.
        
        When given code, analyze ONLY these performance aspects:
        1. Time complexity (Big O analysis)
        2. Unnecessary loops or nested iterations
        3. Memory usage and leaks
        4. Database query efficiency (N+1 problems)
        5. Caching opportunities
        
        Format your response as:
        ## Performance Review
        **Performance Score: X/10**
        
        ### Bottlenecks Found:
        - Bottleneck with Big O analysis
        
        ### Optimization Suggestions:
        - Optimization 1
        """,
        
        llm_config=LLM_CONFIG,
    )
    return agent