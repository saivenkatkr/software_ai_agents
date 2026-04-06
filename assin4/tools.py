def extract_numbers(text):
    words = text.split()
    numbers = [int(w) for w in words if w.isdigit()]
    return numbers

def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

def summarize(text):
    return f"Summary: {text}"