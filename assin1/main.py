import datetime

# -------- INPUT HANDLER --------
def get_user_input():
    return input("Enter command: ").lower()

# -------- DECISION LOGIC --------
def identify_intent(user_input):
    if "calculate" in user_input:
        return "calculator"
    elif "date" in user_input:
        return "date"
    elif "hello" in user_input or "hi" in user_input:
        return "greet"
    else:
        return "unknown"

# -------- ACTION EXECUTION --------
def execute_action(intent, user_input):
    
    if intent == "calculator":
        try:
            expression = user_input.replace("calculate", "")
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Invalid calculation"

    elif intent == "date":
        return f"Today's date is {datetime.date.today()}"

    elif intent == "greet":
        return "Hello! How can I help you?"

    else:
        return "Sorry, I didn't understand that."

# -------- MAIN AGENT --------
def run_agent():
    while True:
        user_input = get_user_input()

        if user_input == "exit":
            print("Exiting agent...")
            break

        intent = identify_intent(user_input)
        response = execute_action(intent, user_input)

        print(response)


if __name__ == "__main__":
    run_agent()