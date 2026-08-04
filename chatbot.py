from datetime import datetime

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I am doing well. Thank you!"
    elif "your name" in user_input:
        return "I am a Rule-Based Chatbot."
    elif "python" in user_input:
        return "Python is a simple and powerful programming language."
    elif "time" in user_input:
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")
    elif "bye" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand your question."

print("===================================")
print(" Welcome to Rule-Based Chatbot ")
print(" Type 'bye' to exit ")
print("===================================")

while True:
    user = input("You: ")
    response = chatbot_response(user)
    print("Bot:", response)
    if "bye" in user.lower():
        break
