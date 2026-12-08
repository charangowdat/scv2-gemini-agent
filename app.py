import uuid

# from agent import ask_agent
from session_manager import process_message


def main():
  
    # Simulate one user session
    

    print("SAP Gemini Agent")
    
    session_id = input("Enter existing Session ID (or press Enter for new): ").strip()
    
    if not session_id:
        session_id = str(uuid.uuid4())
        
    print(f"\nSession ID: {session_id}")
    print("Type 'exit' to quit")
    
    while True:

        user_message = input("\nYou: ")

        if user_message.lower() == "exit":
            break

        try:
            answer = process_message(session_id, user_message)
            print("\nAgent:", answer)

        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    main()