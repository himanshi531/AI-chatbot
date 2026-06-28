import random

intents = {
    "greeting": {
        "patterns": [
            "hi", "hello", "hey", "good morning", "good evening", "good afternoon"
        ],
        "responses": [
            "Hello! 😊 How can I help you today?",
            "Hi there! Welcome!",
            "Hey! Nice to see you."
        ]
    },

    "bye": {
        "patterns": [
            "bye", "goodbye", "see you", "exit"
        ],
        "responses": [
            "Goodbye! Have a wonderful day.",
            "See you again!",
            "Take care!"
        ]
    },

    "thanks": {
        "patterns": [
            "thanks", "thank you", "thanks a lot"
        ],
        "responses": [
            "You're welcome!",
            "Happy to help!",
            "Anytime 😊"
        ]
    },

    "about": {
        "patterns": [
            "who are you", "what are you", "your name"
        ],
        "responses": [
            "I am an AI Chatbot created for the WeIntern AI Internship project."
        ]
    },

    "ai": {
        "patterns": [
            "what is ai", "artificial intelligence", "tell me about ai"
        ],
        "responses": [
            "Artificial Intelligence (AI) enables computers to perform tasks that usually require human intelligence."
        ]
    },

    "python": {
        "patterns": [
            "python", "what is python"
        ],
        "responses": [
            "Python is a powerful programming language used for AI, Web Development, Data Science, and Automation."
        ]
    },

    "internship": {
        "patterns": [
            "internship", "weintern"
        ],
        "responses": [
            "This chatbot is developed as part of the WeIntern Artificial Intelligence Internship."
        ]
    },

    "time": {
        "patterns": [
            "time", "current time"
        ],
        "responses": [
            "Sorry, I cannot tell the live time yet."
        ]
    },

    "weather": {
        "patterns": [
            "weather", "today weather"
        ],
        "responses": [
            "Sorry, I don't have live weather information."
        ]
    },

    "help": {
        "patterns": [
            "help", "can you help me"
        ],
        "responses": [
            "Sure! You can ask me about AI, Python, Internship, Weather, Greetings and more."
        ]
    }
}


def get_response(message):
    message = message.lower()

    for intent in intents.values():
        for pattern in intent["patterns"]:
            if pattern in message:
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand that. Please ask in another way."