# Dictionary storing predefined user messages and their corresponding bot replies
message_reply = {
    "hello":"Hi!",
    "hi":"Hello!",
    "how are you":"I'm fine, thanks!",
    "how are you?":"I'm fine, thanks!",
    "what is your name":"I'm a Python chatbot.",
    "what is your name?":"I'm a Python chatbot.",
    "who made you":"I was created using Python.",
    "who made you?":"I was created using Python.",
    "thank you":"You're welcome!",
    "thank you!":"You're welcome!",
    "bye":"Goodbye!",
    "bye!":"Goodbye!"
}

# Function to process the user's message and display the appropriate response
def conversation(message: str):

    # Check if the entered message exists in the dictionary
    if message in message_reply:
        print(f"Bot: {message_reply[message]}")
    else:
        # Execute if no matching message is found
        print("I am not able to understand your message")


# Keep the chatbot running until the user chooses to exit
while True:

    # Take input from the user and convert it to lowercase
    message = input("You: ").lower()

    # End the conversation if the user says "bye"
    if message in ("bye", "bye!"):
        print("Bot: Goodbye!")
        break

    # Pass the user's message to the chatbot function
    conversation(message)