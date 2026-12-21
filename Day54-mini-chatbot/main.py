# Day 54 - Mini Chatbot
# Concept: Review Project - a simple rule-based chatbot combining strings
# (Day01), dictionaries (Day08), conditionals (Day04), and random responses
# (Day14) - NOT an AI/ML chatbot, just pattern matching on keywords.
# (Day78's "AI Chatbot with NLP" later in the course is the real ML version.)

import random
from datetime import datetime

# --- Rule-based responses: keyword -> list of possible replies ---
# A REAL keyword match, not AI - this is basically a big if/elif in disguise,
# using a dictionary to make it cleaner and easier to extend.
RESPONSES = {
    "hello": ["Hi there!", "Hello!", "Hey, how can I help?"],
    "how are you": ["I'm just a bot, but I'm doing great!", "Doing well, thanks for asking!"],
    "your name": ["I'm MiniBot, your Day 54 project!", "Just call me MiniBot."],
    "time": [],   # special case - handled dynamically below, not from a fixed list
    "bye": ["Goodbye!", "See you later!", "Bye! Have a great day."],
    "thank you": ["You're welcome!", "No problem!", "Anytime!"],
    "thanks": ["You're welcome!", "No problem!", "Anytime!"],
    "help": ["I can chat about: hello, how are you, your name, time, thanks, and bye."],
}

# --- Fallback responses when NOTHING matches - a chatbot should never go silent ---
FALLBACK_RESPONSES = [
    "I'm not sure I understand. Can you rephrase that?",
    "Hmm, I didn't quite get that. Try 'help' to see what I can talk about.",
    "Sorry, I don't know how to respond to that yet.",
]


def get_response(user_input):
    user_input = user_input.lower()   # case-insensitive matching

    # --- Special dynamic response for "time" - can't be a fixed list, it changes ---
    if "time" in user_input:
        current_time = datetime.now().strftime("%H:%M:%S")
        return f"The current time is {current_time}."

    # --- Checking if any known keyword appears ANYWHERE in the user's message ---
    for keyword, responses in RESPONSES.items():
        if keyword in user_input and responses:   # skip "time" since its list is empty
            return random.choice(responses)   # pick a random reply for variety

    # --- Nothing matched - use a fallback instead of crashing or staying silent ---
    return random.choice(FALLBACK_RESPONSES)


def chat():
    print("MiniBot: Hi! I'm MiniBot. Type 'quit' to exit, or 'help' to see what I know.")

    conversation_log = []   # keeping a simple history, like Day16's journal logger

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["quit", "exit"]:
            print("MiniBot: Goodbye! Thanks for chatting.")
            break

        if not user_input.strip():
            print("MiniBot: You didn't say anything - try typing a message.")
            continue

        response = get_response(user_input)
        print(f"MiniBot: {response}")

        conversation_log.append({"user": user_input, "bot": response})

    return conversation_log


# ============================================================
# Run the chat, then show a simple summary at the end
# ============================================================
log = chat()

print(f"\n--- Conversation Summary ---")
print(f"Total exchanges: {len(log)}")

if log:
    save_choice = input("Save this conversation to a file? (y/n): ")
    if save_choice.lower() == "y":
        with open("chat_history.txt", "a") as file:
            file.write(f"\n--- Chat session on {datetime.now().strftime('%Y-%m-%d %H:%M')} ---\n")
            for entry in log:
                file.write(f"You: {entry['user']}\n")
                file.write(f"MiniBot: {entry['bot']}\n")
        print("Conversation saved to chat_history.txt")