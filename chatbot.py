def chatbot():
    while True:
        user=input("You:")
        if user == "hello":
            print("Hi!")
        elif user == "how are you":
            print("I'm fine,thanks!")
        elif user == "bye":
            print("Goodbye!")
            break
chatbot()
