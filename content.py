import random

QUOTES = [
    "Believe in yourself and all that you are.",
    "Great things take time. Keep going!",
    "Every day is a new opportunity to learn.",
    "Success starts with a single step.",
    "Your only limit is your mind."
]


JOKES = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? Because it left its Windows open!",
    "What do you call a computer that sings? A-Dell!",
    "Why did the developer go broke? Because they used up all their cache!"
]


FACTS = [
    "A day on Venus is longer than its year.",
    "Honey can remain edible for thousands of years.",
    "Octopuses have three hearts.",
    "The human brain contains billions of neurons.",
    "Bananas are botanically classified as berries."
]


def get_random_quote():
    """Return a random motivational quote."""

    return random.choice(QUOTES)


def get_random_joke():
    """Return a random joke."""

    return random.choice(JOKES)


def get_random_fact():
    """Return a random interesting fact."""

    return random.choice(FACTS)
