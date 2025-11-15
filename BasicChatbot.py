

def chatbot():
    while True:   
        user = input("You: ").lower()

        if user == "hi":
            print("Bot: Hello!")
        elif user == "how are you":
            print("Bot: I'm fine.")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day...")
            break   
        else:
            print("Bot: Thank you for reaching out to us!")

chatbot()

