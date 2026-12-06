from orchestrator.workflow import SoftwareFactoryOrchestrator


def main():

    print("=" * 55)
    print("          AGENTIC SOFTWARE FACTORY")
    print("=" * 55)

    print("\nTransform your software idea into a working application.")
    print("The AI agents will coordinate the software development process.")

    print("\nEnter your project idea.")
    print("Type 'exit' to quit.")

    user_request = input("\nYour Project Idea: ").strip()

    if user_request.lower() in ["exit", "quit"]:
        print("\nExiting Agentic Software Factory.")
        return

    if not user_request:
        print("\nError: Project idea cannot be empty.")
        return

    # Initialize Central Orchestrator
    orchestrator = SoftwareFactoryOrchestrator()

    # Execute Complete Software Development Workflow
    success = orchestrator.run_workflow(user_request)

    # Display Final Status
    if success:
        print("\nYour software project has been generated successfully!")
    else:
        print("\nSoftware development workflow could not be completed.")


if __name__ == "__main__":
    main()
