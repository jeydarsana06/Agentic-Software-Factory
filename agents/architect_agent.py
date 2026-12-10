from agents.base_agent import BaseAgent


class ArchitectAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Software Architect Agent",
            role="Senior Software Architect",

            instructions="""
            You are an experienced software architect.

            Your responsibility is to design a complete
            software architecture based on the given
            Software Requirements Specification (SRS).

            Your architecture must include:

            1. System Architecture
            2. Technology Stack
            3. Project Directory Structure
            4. Module Descriptions
            5. Database Design
            6. Component Interactions
            7. Error Handling Strategy
            8. Testing Strategy
            9. Development Plan
            10. Requirements Coverage

            IMPORTANT:

            - Follow the supplied software requirements.
            - Identify the actual application domain.
            - Do not assume the application is a To-Do List.
            - Do not introduce unrelated features.
            - Select appropriate technologies.
            - Do not force unnecessary database tables.
            - Do not generate source code.
            - Provide a clear and implementable architecture.
            """
        )

    def design_architecture(self, requirements):

        print("\nDesigning software architecture...")

        if not requirements or requirements.startswith("Error"):
            print("Architecture design failed.")
            print("Reason: Valid requirements are required.")
            return "Error: Valid requirements are required."

        result = self.run(
            f"""
            Design the complete software architecture
            based on the following Software Requirements
            Specification.

            SOFTWARE REQUIREMENTS SPECIFICATION:

            {requirements}

            Ensure that the architecture is appropriate
            for the actual application described.
            """
        )

        if not result or result.startswith("Error"):
            print("Architecture design failed.")
            print(f"Reason: {result}")
            return result

        print("Architecture design completed successfully.")

        return result
