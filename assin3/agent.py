from tools import calculator, get_weather, summarize
from llm import llm_decide

# -------- INPUT --------
def get_user_input():
    return input("Enter command: ")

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
        return "Sorry, I couldn't understand."

# -------- MAIN --------
def run_agent():
    while True:
        user_input = get_user_input()

        if user_input.lower() == "exit":
            print("Exiting...")
            break

        # LLM decides tool
        tool = llm_decide(user_input)

        # LOGS (IMPORTANT for assignment)
        print("User Input:", user_input)
        print("Selected Tool:", tool)

        result = execute_tool(tool, user_input)

        print("Output:", result)
        print("-" * 40)


if __name__ == "__main__":
    run_agent()