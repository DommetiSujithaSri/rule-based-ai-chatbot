responses = {
    "hello": "Hi there! Great to see you!",
    "hi": "Hello!",
    "how are you": "I am fine.",
    "what is your name": "I am PyBot.",
    "who created you": "A B.Tech student created me.",
    "python": "Python is a programming language.",
    "ai": "AI stands for Artificial Intelligence.",
    "help": "• hello / hi / hey       — greeting\n"
        "  • how are you            — my status\n"
        "  • what is your name      — my identity\n"
        "  • who created you        — my origin\n"
        "  • python                 — Python language info\n"
        "  • ai / artificial intelligence — AI basics\n"
        "  • joke                   — I'll tell you a joke\n"
        "  • exit                    — end the chat\n",
}

print("Welcome to PyBot!")
print("Type 'exit' to quit.")
print("Type 'help' to see what I can do..\n")
while True:
    user_input = input("You: ").lower().strip()

    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    reply = responses.get(
        user_input,
        "Sorry, I don't understand."
    )

    print("Bot:", reply)