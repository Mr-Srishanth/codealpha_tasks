def reply(message):
    text = message.lower().strip()
    if text in ("hi", "hello", "hey"):
        return "Hello! How can I help you?"
    if "how are you" in text:
        return "I am fine. How are you?"
    if "your name" in text:
        return "I am a basic Python chatbot."
    if text in ("bye", "goodbye"):
        return "Goodbye! Have a nice day."
    return "Sorry, I do not understand that yet."

def main():
    print("Chatbot started. Type 'bye' to stop.")
    while True:
        message = input("You: ")
        answer = reply(message)
        print("Bot:", answer)
        if message.lower().strip() in ("bye", "goodbye"):
            break

if __name__ == "__main__":
    main()
