import ollama

class MyModel:

    def __init__(self):
        self.messages = []

    def exit(self):
        print("Chat ended!")

    def chat(self, message):
        self.messages.append({
            "role": "user",
            "content": message
        })

        try:
            response = ollama.chat(
                model="llama3.2:1b",
                messages=self.messages
            )

            answer = response["message"]["content"]

            self.messages.append({
                "role": "assistant",
                "content": answer
            })

            return answer

        except Exception as e:
            return f"Error: {e}"

    def create_session(self):
        print("Welcome to My AI Chatbot!")
        print("Type 'exit' to end the chat.\n")

        while True:
            query = input("Prompt: ")

            if query.lower() == "exit":
                self.exit()
                break

            print("AI:", self.chat(query))
            print()


model = MyModel()
model.create_session()
