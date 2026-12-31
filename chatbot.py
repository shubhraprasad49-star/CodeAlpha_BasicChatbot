while True:
    msg = input("You: ").strip().lower()

    if msg == "hello":
        print("Bot: Hi!")
    elif msg == "how are you":
        print("Bot: I'm fine, thanks!")
    elif msg == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I didn't understand.")
        