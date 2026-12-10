from pathlib import Path

from agents.base_agent import BaseAgent


class DocumentationAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Documentation Agent",
            role="Software Technical Documentation Engineer",

            instructions="""
            You are an experienced technical documentation engineer.

            Generate complete and accurate software documentation.

            Include:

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

            IMPORTANT:

            - Describe the actual implemented application.
            - Do not invent features.
            - Use structured Markdown.
            - Include relevant execution commands.
            - Make documentation beginner-friendly.

            Return documentation in Markdown format.
            """
        )

    def generate_documentation(
        self,
        requirements,
        architecture,
        test_results
    ):

        print("\nGenerating project documentation...")

        return self.run(
            f"""
            Generate complete technical documentation
            for the following software project.

            REQUIREMENTS:
            {requirements}

            ARCHITECTURE:
            {architecture}

            TEST RESULTS:
            {test_results}

            Ensure the documentation accurately describes
            the supplied project.
            """
        )

    def save_documentation(
        self,
        documentation,
        project_directory
    ):

        print("\nSaving project documentation...")

        if not documentation or not isinstance(documentation, str):
            print("Error: No valid documentation was generated.")
            return False

        if documentation.startswith("Error"):
            print("Error: Documentation generation failed.")
            return False

        project_directory = Path(project_directory).resolve()

        documentation_folder = (
            project_directory / "documentation"
        )

        file_path = (
            documentation_folder / "project_documentation.md"
        )

        try:

            documentation_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            file_path.write_text(
                documentation,
                encoding="utf-8"
            )

            print(
                f"Documentation saved successfully: {file_path}"
            )

            return True

        except OSError as error:

            print(
                f"Could not save documentation: {error}"
            )

            return False
