def llm_decide(user_input):
    
    # Simulating LLM reasoning
    
    if "calculate" in user_input:
        return "calculator"
    
    elif "weather" in user_input:
        return "weather"
    
    elif "summarize" in user_input:
        return "summarize"
    
    else:
        return "unknown"