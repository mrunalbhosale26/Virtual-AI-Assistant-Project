def get_user_name():
    """Ask the user for their name and return it."""

    while True:
        name = input("Assistant: Hi! I'm Mini Alexa. What's your name? ").strip()

        if name:
            return name

        print("Assistant: Please enter a valid name.")


def build_greeting(name):
    """Create a personalized welcome message."""

    return (
        f"Assistant: Nice to meet you, {name}! "
        "I'm Mini Alexa. Type 'help' to see what I can do."
    )
