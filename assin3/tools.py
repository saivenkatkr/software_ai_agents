def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid expression"

def get_weather():
    return "Weather is sunny, 30°C"

def summarize(text):
    words = text.split()
    return " ".join(words[:5]) + "..." if len(words) > 5 else text