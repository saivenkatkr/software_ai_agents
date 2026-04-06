import datetime

# -------- TOOL 1: Calculator --------
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid expression"

# -------- TOOL 2: Weather (Mock) --------
def get_weather(city="nagpur"):
    # fake data (since no API)
    return f"The weather in {city} is sunny, 30°C"

# -------- TOOL 3: Summarizer --------
def summarize(text):
    words = text.split()
    return " ".join(words[:5]) + "..." if len(words) > 5 else text