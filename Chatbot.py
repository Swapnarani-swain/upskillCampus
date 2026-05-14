print("Simple Chatbot")
print("Type 'bye' to exit\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! How are you?")
    
    elif user == " Fine ! how are you":
        print("Bot: I am fine. What about you?")
    
    elif user == "your name":
        print("Bot: My name is ChatBot.")
    
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    
    else:
        print("Bot: Sorry, I don't understand.")