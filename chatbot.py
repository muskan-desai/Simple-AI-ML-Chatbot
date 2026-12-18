print("Welcome to AI Chatbot!")

name = input("Enter your name: ")
print("Hello", name, "! How can I help you?")

while True:
    msg = input("You: ").lower()

    if msg == "hi":
        print("Chatbot: Hello! How are you?")
    elif msg == "hello":
        print("Chatbot: Hi! How can I help you?")
    elif msg == "thanks":
        print("Chatbot: You're welcome!")
    elif msg == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break
    else:
        print("Chatbot: Sorry, I don't understand.")
