name = input("Bot: What's your name? ")

print(f"Bot: Nice to meet you, {name}!")

while True:
    user = input(f"{name}: ")

    if "hello" in user.lower():
        print(f"Bot: Hello {name}!")

    elif "youtube" in user.lower():
        print("Bot: YouTube is awesome!")

    elif "money" in user.lower():
        print("Bot: Keep learning and building skills.")

    elif user.lower() == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Tell me more.")