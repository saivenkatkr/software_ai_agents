from tools import extract_numbers, calculate_average, summarize
from planner import plan_steps

def run_agent():
    while True:
        user_input = input("Enter task: ")

        if user_input.lower() == "exit":
            print("Exiting...")
            break

        steps = plan_steps(user_input)

        print("Planned Steps:", steps)

        data = user_input
        numbers = []

        for step in steps:

            if step == "extract_numbers":
                numbers = extract_numbers(data)
                print("Extracted Numbers:", numbers)

            elif step == "calculate_average":
                avg = calculate_average(numbers)
                print("Average:", avg)
                data = f"The average is {avg}"

            elif step == "summarize":
                summary = summarize(data)
                print(summary)

        print("-" * 40)


if __name__ == "__main__":
    run_agent()