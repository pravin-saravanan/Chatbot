import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "how are you": ["I'm doing great! How about you?", "All good here!", "Feeling awesome!"],
    "your name": ["I'm PyBot, your virtual assistant.", "You can call me PyBot!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"]
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "I'm not sure I understand. Can you rephrase?"

print("🤖 PyBot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    if "bye" in user_input.lower():
        print("🤖 PyBot:", random.choice(responses["bye"]))
        break
    response = get_response(user_input)
    print("🤖 PyBot:", response)
