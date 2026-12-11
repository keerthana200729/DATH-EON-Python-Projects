import json
import re

# Load FAQ dataset
with open("sample_faq.json", "r") as file:
    data = json.load(file)

greetings = data["greetings"]
faqs = data["faqs"]

# Exit commands
exit_commands = ["bye", "exit", "quit"]

# Greeting response
def check_greeting(message):
    for word in greetings:
        if re.search(r"\b" + re.escape(word) + r"\b", message):
            return "Hello! Welcome to our support chatbot."
    return None

# Find matching FAQs
def find_answers(message):
    answers = []

    for faq in faqs:
        question_words = re.findall(r"\w+", faq["question"].lower())

        keywords = [
            word for word in question_words
            if word not in ["what", "are", "your", "how", "do", "i", "when", "will"]
        ]

        if any(word in message for word in keywords):
            answers.append(faq["answer"])

    return answers

# Main chatbot
def chatbot():
    print("\n========== DATH EON CHATBOT ==========")
    print("Welcome! Ask me anything.")
    print("Type 'bye', 'exit', or 'quit' to stop.")
    print("======================================")

    while True:
        try:
            user_input = input("\nYou: ").strip().lower()

            if not user_input:
                print("Bot: Please enter a message.")
                continue

            # Check exit commands
            if user_input in exit_commands:
                print("Bot: Thank you for chatting. Goodbye!")
                break

            # Check greetings
            greeting = check_greeting(user_input)

            if greeting:
                print("Bot:", greeting)

            # Check multiple FAQ intents
            answers = find_answers(user_input)

            if answers:
                for answer in answers:
                    print("Bot:", answer)

            elif not greeting:
                print("Bot: Sorry, I couldn't understand your question.")
                print("Bot: Please ask about working hours, internship submission, or certificates.")

        except KeyboardInterrupt:
            print("\nBot: Chat ended. Goodbye!")
            break

        except Exception as error:
            print("Bot: Something went wrong. Please try again.")

# Run chatbot
if __name__ == "__main__":
    chatbot()