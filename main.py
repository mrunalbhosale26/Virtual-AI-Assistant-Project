from greetings import get_user_name, build_greeting
from datetime_utils import get_current_date, get_current_time
from calculator import parse_expression
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import show_help

def main():
    """Start and manage the Mini Alexa assistant."""

    print("\n  MINI ALEXA  ")

    # Capture and remember the user's name during this session.
    user_name = get_user_name()
    print(build_greeting(user_name))

    print("\nAssistant: How can I help you today?")
    print("Assistant: Type 'help' to see available commands.")

    # Keep the assistant running until the user exits.
    while True:
        command = input(f"\n{user_name}: ").strip().lower()

        if command in ["exit", "quit", "bye"]:
            print(f"Assistant: Goodbye, {user_name}! Have a great day.")
            break

        elif command in ["hello", "hi", "hey"]:
            print(f"Assistant: Hello again, {user_name}!")

        elif command == "date":
            print("Assistant: Today's date is", get_current_date())

        elif command == "time":
            print("Assistant: The current time is", get_current_time())

        elif command.startswith("calculate"):
            expression = command[len("calculate"):].strip()

            if not expression:
                expression = input("Assistant: Enter your calculation (e.g. 12 + 8): ")

            print("Assistant:", parse_expression(expression))

        elif command == "quote":
            print("Assistant:", get_random_quote())

        elif command == "joke":
            print("Assistant:", get_random_joke())

        elif command == "fact":
            print("Assistant:", get_random_fact())

        elif command == "game":
            play_guessing_game()

        elif command == "recommend":
            print("Assistant:", recommend_activity())

        elif command == "perceptron":
            perceptron_demo()

        elif command == "help":
            show_help()

        else:
            print(
                "Assistant: Sorry, I don't understand that command. "
                "Type 'help' to see what I can do."
            )


if __name__ == "__main__":
    main()
