from datetime import datetime

def recommend_activity(hour=None):
    """Recommend an activity based on the current time."""

    if hour is None:
        hour = datetime.now().hour

    if 5 <= hour < 12:
        return "Good morning! A morning walk or breakfast would be a great choice."

    elif 12 <= hour < 17:
        return "It's afternoon! This is a good time for studying or having lunch."

    elif 17 <= hour < 21:
        return "It's evening! You could exercise or relax."

    else:
        return "It's late! You should relax and get some proper rest."

def perceptron_demo():
    """Demonstrate a simple perceptron using three inputs."""

    print("Assistant: Let's try a simple perceptron.")
    print("Enter three numeric inputs.")

    try:
        input1 = float(input("Input 1: "))
        input2 = float(input("Input 2: "))
        input3 = float(input("Input 3: "))

    except ValueError:
        print("Assistant: Invalid input. Please enter numbers only.")
        return

    # Fixed weights and bias used by this perceptron.
    weight1 = 0.5
    weight2 = -0.4
    weight3 = 0.3
    bias = 0.1

    # Forward propagation: calculate the weighted sum.
    weighted_sum = (
        input1 * weight1
        + input2 * weight2
        + input3 * weight3
        + bias
    )

    # Step activation function.
    output = 1 if weighted_sum > 0 else 0

    print("Assistant: Perceptron calculation completed.")
    print("Weighted sum:", round(weighted_sum, 2))
    print("Perceptron output:", output)
