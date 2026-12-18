# MINI ALEXA – MANUAL TESTING REPORT

## 1. Introduction

This document records the manual testing performed on the Mini Alexa Virtual AI Assistant. The purpose of testing is to verify that the implemented features work correctly, produce the expected outputs, and handle invalid inputs gracefully without causing the application to crash.

The testing covers the functional requirements and acceptance criteria defined in the project requirements document (PRD).

## 2. Testing Environment

- **Project:** Virtual AI Assistant (Mini Alexa)
- **Programming Language:** Python 3.11.7
- **Editor:** Visual Studio Code
- **Operating System:** Windows
- **Testing Method:** Manual Testing and Command-Line Verification
- **Execution Mode:** Offline Command-Line Application

## 3. Test Cases

| Test ID | Feature | Test Input / Action | Expected Result | Actual Result | Status |
|---------|---------|---------------------|-----------------|---------------|--------|
| TC-01 | Application startup | Run `python main.py` | Assistant starts successfully | Application launched successfully and displayed the welcome message. | PASS |
| TC-02 | Name capture | Enter a valid name | Assistant accepts the name | Assistant accepted the entered name and used it during the session. | PASS |
| TC-03 | Blank name validation | Press Enter without entering a name | Assistant asks for a valid name | Assistant displayed a valid-name message and requested the name again. | PASS |
| TC-04 | Personalized greeting | Enter a valid name | Assistant displays a personalized greeting | Assistant displayed a greeting containing the entered name. | PASS |
| TC-05 | Session name memory | Enter a name, then use `hello` later in the same session | Assistant remembers and reuses the entered name | After entering `Mrunal`, the later `hello` command returned: "Hello again, Mrunal!" | PASS |
| TC-06 | Help menu | Enter `help` | All supported commands are displayed | Help menu displayed the available commands. | PASS |
| TC-07 | Date command | Enter `date` | Current date is displayed | Assistant displayed the current date. | PASS |
| TC-08 | Time command | Enter `time` | Current time is displayed | Assistant displayed the current system time. | PASS |
| TC-09 | Addition | Enter `calculate 12 + 8` | Result is 20 | Addition was successful. Additional test: `3+4` returned 7. | PASS |
| TC-10 | Subtraction | Enter `calculate 15-5` | Result is 10 | Subtraction returned 10. | PASS |
| TC-11 | Multiplication | Enter `calculate 6*4` | Result is 24 | Multiplication returned 24. | PASS |
| TC-12 | Division | Enter `calculate 20/5` | Result is 4 | Division returned 4. | PASS |
| TC-13 | Division by zero | Enter `calculate 5/0` | Error message is displayed | Assistant displayed `Error: Cannot divide by zero.` without crashing. | PASS |
| TC-14 | Invalid calculation | Enter `calculate abc` | Invalid calculation message is displayed | Assistant displayed an invalid-calculation message. | PASS |
| TC-15 | Random quote | Enter `quote` at least five times | Quotes are displayed, with at least two different outputs | Six requests produced multiple different motivational quotes. | PASS |
| TC-16 | Random joke | Enter `joke` at least five times | Jokes are displayed, with at least two different outputs | Five requests produced multiple different jokes. | PASS |
| TC-17 | Random fact | Enter `fact` at least five times | Facts are displayed, with at least two different outputs | Seven requests produced multiple different interesting facts. | PASS |
| TC-18 | Guessing game | Enter `game` and make guesses | Higher/lower hints or a correct-guess message are displayed | Game displayed a higher hint and accepted a correct guess. | PASS |
| TC-19 | Invalid game input and attempt limit | Enter invalid guesses and use all five attempts | Invalid-input messages appear and the game ends after five attempts | Invalid text and out-of-range guesses were handled. Hints were displayed, and the game ended after five attempts with the correct answer revealed. | PASS |
| TC-20 | Activity recommendation | Enter `recommend` | An activity is suggested based on the current time | Tested hours 8, 14, 18 and 23. All four time-based recommendations were correct. The application also generated the appropriate recommendation using the current system time. | PASS |
| TC-21 | Perceptron calculation | Enter `perceptron`, then numeric inputs | Weighted sum and perceptron output are displayed | With inputs 5, 3 and 6, the weighted sum was 3.2 and the perceptron output was 1. | PASS |
| TC-22 | Invalid perceptron input | Enter `perceptron`, then enter `abc` | Invalid numeric input message is displayed | Assistant displayed an invalid-input message and returned without crashing. | PASS |
| TC-23 | Unknown command | Enter `weather` | Assistant displays a fallback message | Assistant displayed a message explaining that it did not understand the command and suggested using help. | PASS |
| TC-24 | Graceful exit | Enter `exit` | Assistant displays goodbye and terminates | Assistant displayed a personalized goodbye message and terminated successfully. | PASS |

## 4. Additional Verification

| Verification | Command / Action | Result | Status |
|--------------|------------------|--------|--------|
| Python syntax verification | `python -m compileall .` | Compilation completed without syntax errors. | PASS |
| Application execution | `python main.py` | Application launched and accepted user commands successfully. | PASS |
| Activity recommendation integration | Enter `recommend` in the running application | Correct recommendation was generated using the current system time. | PASS |

## 5. Testing Conclusion

The Mini Alexa Virtual AI Assistant was tested using 24 manual test cases covering its major functional features and expected behavior.

The testing included application startup, user-name capture, personalized greetings, session name memory, help functionality, date and time utilities, arithmetic operations, random content generation, the number guessing game, time-based activity recommendations, and the perceptron demonstration.

Random content generation was tested repeatedly. The quote, joke, and fact commands each produced at least two different outputs across five or more requests.

Invalid inputs were also tested for name capture, calculations, the guessing game, and perceptron inputs. The application handled these cases gracefully without unexpected termination.

All 24 listed test cases passed based on the recorded test results. Additional syntax and application execution checks were also completed successfully.

The testing results indicate that the implemented Mini Alexa features function as expected in the tested environment and satisfy the tested functional requirements and acceptance criteria.