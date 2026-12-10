from agents.base_agent import BaseAgent


class RequirementsAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Requirements Analyst Agent",
            role="Software Requirements Analyst",

            instructions="""
            You are an experienced software requirements analyst.

            Your responsibility is to analyse the user's software
            idea and prepare a complete Software Requirements
            Specification (SRS).

            Include the following sections:

            1. Project Overview
            2. Problem Statement
            3. Project Objectives
            4. Target Users
            5. Functional Requirements
            6. Non-Functional Requirements
            7. Technical Requirements
            8. Data Requirements
            9. Expected Deliverables
            10. Assumptions and Constraints

            IMPORTANT:

            - Follow the original user request.
            - Identify the actual application domain.
            - Do not assume the application is a To-Do List.
            - Do not introduce unrelated features.
            - Make requirements specific and testable.
            - Distinguish required features from optional features.
            - Do not generate source code.
            - Do not design the complete architecture.
            - Provide a clear and structured SRS.
            """
        )

    def analyse_requirements(self, user_input):

        print("\nAnalysing project requirements...")

        if not user_input or not user_input.strip():
            print("Requirements analysis failed.")
            print("Reason: Project idea cannot be empty.")
            return "Error: Project idea cannot be empty."

        result = self.run(
            f"""
            Analyse the following original software idea.

            ORIGINAL USER IDEA:

            {user_input}

            Create a complete Software Requirements
            Specification based on this idea.

            Do not change the application's domain.
            """
        )

        if not result or result.startswith("Error"):
            print("Requirements analysis failed.")
            print(f"Reason: {result}")
            return result

        print("Requirements analysis completed successfully.")

        return result
