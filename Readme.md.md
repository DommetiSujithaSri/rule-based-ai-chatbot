# Rule-Based AI Chatbot

## Project Overview

This project is a simple Rule-Based AI Chatbot developed using Python. The chatbot responds to predefined user inputs using a dictionary (hash map) and demonstrates the basic concepts of Artificial Intelligence, control flow, loops, and decision-making.

This project is designed for beginners and serves as a foundation for understanding how chatbots work before learning Machine Learning and Generative AI.

---

## Features

* User-friendly command-line interface
* Continuous conversation using a while loop
* Dictionary-based knowledge base
* Case-insensitive input handling
* Default response for unknown inputs
* Exit command to end the conversation
* Simple and easy-to-understand Python code

---

## Technologies Used

* Python 3

---

## Project Structure

```text
Rule-Based-AI-Chatbot/
│
├── chatbot.py
├── README.md
└── screenshots/
```

---

## Supported Commands

| User Input        | Bot Response                        |
| ----------------- | ----------------------------------- |
| hello             | Greeting message                    |
| hi                | Greeting message                    |
| how are you       | Status response                     |
| what is your name | Bot introduction                    |
| who created you   | Creator information                 |
| python            | Python information                  |
| ai                | Artificial Intelligence information |
| help              | Available commands                  |
| bye               | Goodbye message                     |
| exit              | Terminates the chatbot              |

---

## How to Run

### Step 1: Install Python

Download and install Python 3 from:

https://www.python.org

### Step 2: Save the Program

Save the chatbot code as:

```text
chatbot.py
```

### Step 3: Run the Program

Open Terminal or Command Prompt and execute:

```bash
python chatbot.py
```

---

## Sample Output

```text
Welcome to PyBot!
Type 'exit' to quit.

You: hello
Bot: Hi there!

You: python
Bot: Python is a programming language.

You: ai
Bot: AI stands for Artificial Intelligence.

You: exit
Bot: Goodbye!
```

---

## Algorithm

1. Create a dictionary containing predefined questions and responses.
2. Display a welcome message.
3. Start a continuous while loop.
4. Accept user input.
5. Convert input to lowercase and remove extra spaces.
6. Check whether the user entered "exit".
7. Retrieve the response using the dictionary `.get()` method.
8. Display the response.
9. Repeat until the user exits.

---

## Future Enhancements

* Add more user intents
* Integrate Natural Language Processing (NLP)
* Add voice-based interaction
* Store chat history
* Develop a graphical user interface (GUI)
* Connect with Machine Learning models

---

## Learning Outcomes

Through this project, I learned:

* Python basics
* Dictionaries (Hash Maps)
* Loops and Conditions
* User Input Handling
* Rule-Based Artificial Intelligence
* Chatbot Development Fundamentals

---

## Conclusion

The Rule-Based AI Chatbot successfully demonstrates the fundamental concepts of Artificial Intelligence using simple Python programming. This project provides a strong foundation for building advanced AI applications in the future.
