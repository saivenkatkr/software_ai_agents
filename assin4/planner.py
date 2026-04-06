def plan_steps(user_input):
    
    steps = []

    if "average" in user_input:
        steps.append("extract_numbers")
        steps.append("calculate_average")

    if "summarize" in user_input:
        steps.append("summarize")

    return steps