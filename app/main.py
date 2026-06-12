from app.agent import run_agent

if __name__ == "__main__":
    print("Travel Agent started. Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break
        response = run_agent(user_input)
        print(f"Agent: {response}\n")
