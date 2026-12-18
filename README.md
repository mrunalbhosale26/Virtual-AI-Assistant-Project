# Virtual AI Assistant (Mini Alexa)

## 1. Project Overview

Mini Alexa is a beginner-friendly, text-based virtual assistant developed using Python.

It runs entirely in the terminal and uses rule-based logic to identify user commands and provide appropriate responses.

The project demonstrates fundamental Python programming concepts and introduces basic Artificial Intelligence, Machine Learning, and Deep Learning concepts through simple practical examples.

## 2. Features

1. Greeting and user name capture with session memory.
2. Current date and time.
3. Basic calculator supporting addition, subtraction, multiplication, and division.
4. Random motivational quotes.
5. Random jokes.
6. Random interesting facts.
7. Number guessing game with five attempts.
8. Interactive help menu.
9. Graceful application exit.
10. Time-based activity recommendations.
11. Simplified perceptron demonstration.

## 3. Technologies Used

- Python 3.11.7
- Python Standard Library
- Visual Studio Code
- Windows Terminal / PowerShell

## 4. Project Structure

```text
virtual-ai-assistant/
│
├── main.py
├── greetings.py
├── datetime_utils.py
├── calculator.py
├── content.py
├── game.py
├── ai_concepts.py
├── help_menu.py
├── README.md
└── TESTING.md
```

## 5. Installation and Execution

### Prerequisites

- Python 3.11.7 or a compatible Python 3.x installation.
- Visual Studio Code (recommended).

### Steps

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Verify that Python is installed:

   ```powershell
   python --version
   ```

4. Run the application:

   ```powershell
   python main.py
   ```

No external libraries, APIs, datasets, or internet connection are required.

## 6. Available Commands

| Command            | Description                                     |
|--------------------|-------------------------------------------------|
| `hello`            | Display a personalized greeting                 |
| `date`             | Display the current date                        |
| `time`             | Display the current time                        |
| `calculate 12 + 8` | Perform arithmetic                              |
| `quote`            | Display a motivational quote                    |
| `joke`             | Display a random joke                           |
| `fact`             | Display an interesting fact                     |
| `game`             | Start the number guessing game                  |
| `recommend`        | Recommend an activity based on the current time |
| `perceptron`       | Run the perceptron demonstration                |
| `help`             | Display available commands                      |
| `exit`             | Close the assistant                             |
| `quit`             | Close the assistant                             |
| `bye`              | Close the assistant                             |

## 7. AI Concepts Demonstrated

### 7.1 Rule-Based System

The assistant uses conditional statements such as `if`, `elif`, and `else` to identify commands and select appropriate responses.

### 7.2 Activity Recommendation

The assistant uses the current hour as an input and applies predefined conditions to recommend suitable activities for different times of the day.

### 7.3 Simplified Perceptron

The perceptron demonstration uses three numerical inputs, fixed weights, and a bias to calculate a weighted sum.

A step activation function produces a binary output of either 0 or 1.

**Weighted Sum:**

Weighted Sum = (Input1 × Weight1) + (Input2 × Weight2) + (Input3 × Weight3) + Bias

The demonstration illustrates the basic forward calculation of a perceptron. It does not involve model training.

## 8. Testing

The application was tested using manual test cases covering:

- Application startup and user name capture.
- Session name memory and personalized greetings.
- Help functionality.
- Date and time commands.
- Arithmetic operations and invalid calculations.
- Division-by-zero handling.
- Repeated quote, joke, and fact requests to verify different outputs.
- Guessing game hints, invalid inputs, and attempt limits.
- Time-based activity recommendations.
- Perceptron calculations and invalid numeric inputs.
- Unknown commands and graceful termination.

Additional Python syntax verification was performed using `python -m compileall .`.

The detailed test cases and recorded results are documented in `TESTING.md`.

## 9. Project Limitations

- The assistant uses predefined rules rather than a trained AI model.
- It supports text-based interaction only.
- User information is retained only during the current application session.
- It does not require external APIs or services.

## 10. Conclusion

Mini Alexa demonstrates how Python functions, loops, conditional statements, exception handling, and standard library modules can be combined to develop a simple interactive virtual assistant.

The project provides practical exposure to rule-based Artificial Intelligence and introductory Machine Learning and Deep Learning concepts through a simplified perceptron demonstration.