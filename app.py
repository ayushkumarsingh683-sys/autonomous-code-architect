# app.py
from src.graph import compiled_workflow
from src.state import AgentState

def main():
    # Define the initial execution state for the agent network
    initial_state: AgentState = {
        "task": "Create a secure Python function that encrypts a text string using AES-256.",
        "generated_code": "",
        "feedback": "None",
        "iterations": 0,
        "status": "fail"
    }
    
    print("🚀 Booting Autonomous Agentic Code Graph Engine...")
    
    # Run the compiled LangGraph workflow
    final_output = compiled_workflow.invoke(initial_state)
    
    print("\n🎉 [SUCCESS]: Final Deployment Build Complete!")
    print("==================================================")
    print(final_output['generated_code'])
    print("==================================================")

if __name__ == "__main__":
    main()