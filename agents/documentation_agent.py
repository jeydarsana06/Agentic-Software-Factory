from agents.base_agent import BaseAgent
from pathlib import Path


class DocumentationAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Documentation Agent",

            role="Software Technical Documentation Engineer",

            instructions="""
            You are an experienced technical documentation engineer.

            Your responsibility is to generate complete and clear
            documentation for software projects.

            Prepare documentation containing:

            1. Project Overview
            2. Objectives
            3. Features and Functionalities
            4. Technology Stack
            5. System Architecture
            6. Project Directory Structure
            7. Database Design
            8. Module Descriptions
            9. Installation Instructions
            10. Execution Instructions
            11. Testing Summary
            12. Future Enhancements

            IMPORTANT REQUIREMENTS:

            - Use the supplied requirements and architecture.
            - Describe the actual implemented application.
            - Do not invent features that are not implemented.
            - Use clear headings and structured Markdown.
            - Include relevant code execution commands.
            - Make the documentation beginner-friendly.

            Return the documentation in Markdown format.
            """
        )

        self.documentation_folder = (
            Path(__file__).resolve().parent.parent / "documentation"
        )

        self.documentation_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def generate_documentation(
        self,
        requirements,
        architecture,
        test_results
    ):

        print("\nGenerating project documentation...")

        result = self.run(
            f"""
            Generate complete technical documentation
            for the following software project.

            PROJECT REQUIREMENTS:

            {requirements}

            SOFTWARE ARCHITECTURE:

            {architecture}

            TESTING RESULTS:

            {test_results}

            Ensure the documentation accurately reflects
            the supplied project information.
            """
        )

        return result

    def save_documentation(self, documentation):

        print("\nSaving project documentation...")

        if not documentation or not isinstance(documentation, str):
            print("Error: No valid documentation was generated.")
            return False

        if documentation.startswith("Error:"):
            print(documentation)
            return False

        file_path = (
            self.documentation_folder / "project_documentation.md"
        )

        file_path.write_text(
            documentation,
            encoding="utf-8"
        )

        print(f"Documentation saved successfully: {file_path}")

        return True
