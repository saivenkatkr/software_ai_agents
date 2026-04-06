from tools import calculator, get_weather, summarize

# -------- INPUT --------
def get_user_input():
    return input("Enter command: ").lower()

# -------- DECISION --------
def decide_tool(user_input):
    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarize"
    else:
        return "unknown"

# -------- EXECUTION --------
def execute_tool(tool, user_input):
    
    if tool == "calculator":
        expression = user_input.replace("calculate", "")
        return calculator(expression)

    elif tool == "weather":
        return get_weather()

    elif tool == "summarize":
        text = user_input.replace("summarize", "")
        return summarize(text)

    else:
        return "Tool not found"

# -------- MAIN AGENT --------
def run_agent():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting...")
            break

        tool = decide_tool(user_input)
        result = execute_tool(tool, user_input)

        print("Result:", result)


if __name__ == "__main__":
    run_agent()