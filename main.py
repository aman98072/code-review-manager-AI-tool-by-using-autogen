import autogen
import sys
from config import LLM_CONFIG
from agents.quality_agent import create_quality_agent
from agents.security_agent import create_security_agent
from agents.performance_agent import create_performance_agent
from agents.orchestrator import create_orchestrator

def read_code(file_path: str) -> str:
    """Read code from file"""
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' nahi mili!")
        sys.exit(1)

def run_code_review(code: str):
    """
    Main function - run all agents
    """
    print("\n🚀 AutoGen Code Reviewer starting...\n")
    print("=" * 50)
    
    quality_agent    = create_quality_agent()
    security_agent   = create_security_agent()
    performance_agent = create_performance_agent()
    orchestrator, user_proxy = create_orchestrator()
    
    # Make groupChat - here all agents communicate each others
    group_chat = autogen.GroupChat(
        agents=[
            user_proxy,        # Human proxy
            orchestrator,      # Master coordinator
            quality_agent,     # Quality checker
            security_agent,    # Security checker
            performance_agent, # Performance checker
        ],
        messages=[],           # blank message
        max_round=10,          # Maximum 10 rounds communication
    )
    
    # GroupChatManager = its decides who speaks next based on the conversation flow and agent priorities
    manager = autogen.GroupChatManager(
        groupchat = group_chat,
        llm_config = LLM_CONFIG,
    )
    
    # Start Review - user_proxy sends message to orchestrator
    user_proxy.initiate_chat(
        manager,
        message=f"""
        Please review the following code:
                
        ```python
                {code}
        ```
        
        QualityReviewer: Check code quality.
        SecurityReviewer: Check security vulnerabilities.
        PerformanceReviewer: Check performance issues.
        Orchestrator: Compile the final report.
        """
    )

if __name__ == "__main__":
    # pick a code file path from command line argument, if not provided use default example code

    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        code = read_code(file_path)
    else:
        # Example code — testing ke liye
        code = """
            def get_user(user_id):
                password = "admin123"  # Hardcoded password!
                query = f"SELECT * FROM users WHERE id = {user_id}"  # SQL Injection!
                result = []
                for i in range(len(database)):
                    for j in range(len(database[i])):  # Nested loops - inefficient!
                        if database[i][j] == user_id:
                            result.append(database[i][j])
                return result
        """
    
    run_code_review(code)