from datetime import datetime

print("================================")
print("   WELCOME TO SMART AI CHATBOT")
print("================================")

name = input("Enter your name: ")
print(f"Hello {name}! Welcome to my AI Chatbot.")
print("Type 'bye' to exit.")
print("--------------------------------")

while True:
    msg = input("You: ").lower().strip()

    if msg in ["hi", "hello", "hey"]:
        print("Bot: Hello! How are you?")

    elif "your name" in msg:
        print("Bot: I am Smart AI Chatbot.")

    elif "how are you" in msg:
        print("Bot: I am fine! How can I help you?")

    elif "your name" in msg:
        print("Bot: My name is Smart AI Chatbot.")

    elif "time" in msg:
        print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))

    elif "date" in msg:
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif "python" in msg:
        print("Bot: Python is a popular programming language.")

    elif "thank" in msg:
        print("Bot: You are most welcome!")

    elif msg == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't know that yet.")
        print("Bot: Please ask me something else.")
