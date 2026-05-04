import datetime

print("===================================")
print("      AI CHATBOT SYSTEM")
print("===================================")

name = input("Enter your name: ")

print("Hello", name + "!")
print("Type 'bye' to exit.\n")

while True:

    msg = input(name + ": ").lower()

    # Greetings
    if msg == "hello" or msg == "hi":
        print("Bot: Hello! How can I help you?")

    # Asking bot name
    elif msg == "what is your name":
        print("Bot: My name is AI ChatBot.")

    # Asking about AI
    elif msg == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    # Asking time
    elif msg == "time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    # Asking date
    elif msg == "date":
        current_date = datetime.date.today()
        print("Bot: Today's date is", current_date)

    # Asking about cloud computing
    elif msg == "what is cloud computing":
        print("Bot: Cloud computing provides services like")
        print("     storage, servers and software over internet.")

    # Asking about Python
    elif msg == "what is python":
        print("Bot: Python is a high-level programming language.")

    # Asking about machine learning
    elif msg == "what is machine learning":
        print("Bot: Machine Learning allows systems")
        print("     to learn automatically from data.")

    # Help command
    elif msg == "help":
        print("Bot: You can ask questions like:")
        print("     hello")
        print("     what is ai")
        print("     what is python")
        print("     time")
        print("     date")
        print("     what is cloud computing")

    # Exit
    elif msg == "bye":
        print("Bot: Goodbye", name + "!")
        print("Bot: Have a nice day.")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that.")