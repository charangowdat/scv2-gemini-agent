from agent import ask_agent


def main():

    print("SAP Gemini Agent")
    print("Type 'exit' to quit")

    while True:

        user_message = input("\nYou: ")

        if user_message.lower() == "exit":
            break

        try:
            answer = ask_agent(user_message)
            print("\nAgent:", answer)

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()