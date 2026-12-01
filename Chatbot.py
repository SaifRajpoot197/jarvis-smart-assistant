import json

try:
    with open("brain.json", "r") as file:
        memory = json.load(file)
except:
    memory = {}

friends = ["Jason","Lucia","Mandy"]

def ai_brain(question):
    question = question.lower()

    if question in memory:
        return memory[question]

    if "even" in question or "odd" in question:
        try:
            num = int(''.join(filter(str.isdigit, question)))
            if num % 2 == 0:
                return f"{num} is Even!"
            else:
                return f"{num} is Odd!"
        except:
            return "Give me a number to check!"

    if "+" in question or "-" in question or "*" in question or "/" in question or "%" in question:
        try:
            answer = eval(question)
            return f"The answer is {answer}"
        except:
            return "I can't evaluate this!"

    if "hello" in question or "hi" in question:
        return "Hello! How are you?"
    elif "how are you" in question:
        return "I am great! Learning with Jason!"
    elif "your name" in question:
        return "My name is Jarvis!"
    elif "your owner name" in question:
        return "My owner name is Saif!"
    elif "your favourite color" in question:
        return "Black is my favourite color"
    elif "who is my friend" in question:
        return f"Your friends are {', '.join(friends)}"
    else:
        print("Jarvis: I don't know this. Teach me!")
        new_answer = input("What should I say? ")
        memory[question] = new_answer
        with open("brain.json", "w") as file:
            json.dump(memory, file)
        return "Thank you! I learned it!"

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bye! Nice to talk with you.")
        break
    print("Jarvis:", ai_brain(user))