from responses import responses

print("=" * 40)
print("      Rule-Based Python Chatbot")
print("Type 'bye' to exit.")
print("=" * 40)

while True:

    user = input("You : ").lower().strip()

    if user == "bye":
        print("Bot :", responses["bye"])
        break

    found = False

    for key in responses:

        if key in user:
            print("Bot :", responses[key])
            found = True
            break

    if not found:
        print("Bot : Sorry, I don't understand that.")