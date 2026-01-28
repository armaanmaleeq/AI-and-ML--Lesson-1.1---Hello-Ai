def chatbot():
    print("\nHello! I am your AI Chatbot!")
    name = input("What's your name? ").strip()
    
    if not name:
        name = "Friend"
    print(f"Nice to meet you, {name}!")
    
    print("Let's have a conversation!")
    
    while True:
        user_input = input(f"{name}: ").lower()
        
        if any(word in user_input for word in ["hi", "hey", "hello", "good morning"]):
            print(f"Bot: Hello {name}! How are you?")
        
        elif any(word in user_input for word in ["bye", "see you", "good bye", "exit"]):
            print(f"Bot: Goodbye {name}! Have a great day!")
            break
        
        elif "how are you" in user_input:
            print("Bot: I'm great! Thanks for asking.")
        
        elif "happy" in user_input:
            print("Bot: I'm glad to hear that!")
            
        elif "sad" in user_input:
            print("Bot: I'm sorry to hear that. Please feel free to tell me anything.")
            
        else:
            print("Bot: That's interesting! Tell me more...")

chatbot()