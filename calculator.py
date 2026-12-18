import re

def calculate(num1, operator, num2):
    """Perform arithmetic based on the given operator."""

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error: Cannot divide by zero."
        return num1 / num2

    return "Error: Invalid operator."


def parse_expression(expression):
    """Parse and calculate an arithmetic expression."""

    pattern = r"^\s*(-?(?:\d+(?:\.\d*)?|\.\d+))\s*([+\-*/])\s*(-?(?:\d+(?:\.\d*)?|\.\d+))\s*$"

    match = re.fullmatch(pattern, expression)

    if not match:
        return "Error: Enter a valid calculation, e.g. 12 + 8"

    try:
        num1 = float(match.group(1))
        operator = match.group(2)
        num2 = float(match.group(3))

        result = calculate(num1, operator, num2)

        if isinstance(result, (int, float)):
            if result.is_integer():
                result = int(result)

            return f"The result is {result}"

        return result

    except ValueError:
        return "Error: Please enter valid numbers."
