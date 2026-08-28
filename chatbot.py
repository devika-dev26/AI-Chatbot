print("🤖 AI Student Assistant")
print("Ask me about AI, internships, or career guidance.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! All the best! 👋")
        break

    elif "internship" in user:
        print("Bot: You can find internships on platforms like Internshala, LinkedIn, and Unstop.")

    elif "ai" in user:
        print("Bot: AI is the field of building systems that perform tasks that normally require human intelligence.")

    elif "career" in user or "job" in user:
        print("Bot: For an AI or Data Science career, focus on Python, SQL, statistics, machine learning, and projects.")

    elif "python" in user:
        print("Bot: Python is one of the most useful languages for AI and Data Science.")

    else:
        print("Bot: Sorry, I don't understand that yet.")
