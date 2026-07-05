from agent import CareerPilotAgent


def print_banner():

    print("=" * 60)
    print("        CareerPilot AI")
    print(" Your Intelligent Career Assistant")
    print("=" * 60)

    print("\nAvailable Commands:")
    print("- Analyze my resume")
    print("- Match my resume with a job")
    print("- Write a cover letter")
    print("- Prepare me for an interview")
    print("- Analyze my skills")
    print("- Create my career roadmap")
    print("\nType 'exit' to quit.\n")


def main():

    agent = CareerPilotAgent()

    print_banner()

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":

            print("\nThank you for using CareerPilot AI.")
            break

        try:

            response = agent.handle_request(user_input)

            print("\nCareerPilot:\n")
            print(response)

        except Exception as e:

            print("\nAn error occurred:")
            print(e)


if __name__ == "__main__":
    main()