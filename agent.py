from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

# 1. Define a simple tool that the agent can use
@tool
def get_weather(location: str) -> str:
    """Get the current weather for a given location."""
    # In a real application, this would call a weather API.
    if location.lower() == "tokyo":
        return "It is currently 20 degrees Celsius and sunny in Tokyo."
    elif location.lower() == "london":
        return "It is currently 15 degrees Celsius and raining in London."
    return f"It is 22 degrees Celsius and clear in {location}."

# 2. Initialize the LLM (ensure you have the model pulled in Ollama)
llm = ChatOllama(model="qwen2.5:7b")

# 3. Bind the tool to the LLM so it knows the tool exists
llm_with_tools = llm.bind_tools([get_weather])

# Global message history to remember the conversation
chat_history = []

def run_agent(user_input: str) -> str:
    global chat_history
    print(f"\nUser: {user_input}")
    
    chat_history.append(HumanMessage(content=user_input))
    
    # Step 1: The Agent (LLM) thinks and decides whether to use a tool
    response = llm_with_tools.invoke(chat_history)
    chat_history.append(response)
    
    # Step 2: Check if the Agent decided to call any tools
    if response.tool_calls:
        for tool_call in response.tool_calls:
            print(f"🤖 Agent decided to call tool: '{tool_call['name']}' with arguments: {tool_call['args']}")
            
            # Step 3: Execute the tool 
            if tool_call['name'] == "get_weather":
                # Run the tool and get the result
                tool_result = get_weather.invoke(tool_call['args'])
                print(f"🔧 Tool returned: {tool_result}")
                
                # Step 4: Give the tool's result back to the Agent
                tool_message = ToolMessage(
                    content=tool_result,
                    name=tool_call['name'],
                    tool_call_id=tool_call['id']
                )
                chat_history.append(tool_message)
                
        # Step 5: Agent formulates the final answer based on all tool results
        final_response = llm_with_tools.invoke(chat_history)
        chat_history.append(final_response)
        print(f"🤖 Agent Final Answer: {final_response.content}")
        return final_response.content
                
    else:
        # The agent didn't need a tool and answered directly
        print(f"🤖 Agent Answer: {response.content}")
        return response.content

def clear_history():
    global chat_history
    chat_history = []

if __name__ == "__main__":
    print("--- Starting Basic Agentic AI Program ---")
    
    # Example 1: Asking a question that requires the tool
    print(run_agent("What is the weather like in Tokyo?"))
    
    # Example 2: Asking a general question that doesn't need the tool
    print(run_agent("Hi! Can you introduce yourself?"))
