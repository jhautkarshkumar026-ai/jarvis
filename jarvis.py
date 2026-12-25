class Jarvis:
    def __init__(self):
        self.name = "Jarvis"

    def respond(self, command):
        command = command.lower()

        if "hello" in command:
            return "Hello! I am Jarvis. How can I help you?"

        elif "your name" in command:
            return "My name is Jarvis."

        elif "how are you" in command:
            return "I am working perfectly."

        else:
            return "I am learning. Please try another command."


assistant = Jarvis()

print("JARVIS AI is ready!")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Jarvis: Goodbye!")
        break

    print("Jarvis:", assistant.respond(user_input))
