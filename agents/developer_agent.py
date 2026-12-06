import re
from pathlib import Path

from agents.base_agent import BaseAgent


class DeveloperAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Developer Agent",
            role="Senior Python Software Developer",
            instructions="""
            You are an experienced Python software developer.

            Your responsibility is to implement the exact software
            application requested by the user.

            IMPORTANT PROJECT REQUIREMENTS:

            1. Follow the original user request.
            2. Follow supplied software requirements.
            3. Follow supplied software architecture.
            4. Never substitute the requested application with
               an unrelated application.
            5. Identify main domain entities and implement required
               functionality for those entities.
            6. Generate complete, executable source code.
            7. Implement all required modules.
            8. Use clean, modular Python code.
            9. Include proper error handling.
            10. Implement database relationships correctly.
            11. Include appropriate comments and docstrings.
            12. Generate meaningful and executable unit tests.

            13. Ensure tests validate actual application features.

            14. Use pytest consistently for all generated tests.

            15. Every test file must include all required imports.

            16. Every test function must contain a complete,
                executable implementation.

            17. Never generate empty or incomplete test blocks.

            18. Every pytest.raises() statement must contain
                a complete context manager block with a valid
                statement inside it.

            19. Every fixture must return the required test objects.

            20. Ensure test function indentation and Python syntax
                are valid.

            21. Include pytest in requirements.txt whenever
                pytest-based tests are generated.

            22. Include README.md explaining the application.

            DOMAIN CONSISTENCY:

            The original user request is the primary description.

            For example, if the user requests a Student Management
            System, implement:
            - Student management
            - Student CRUD operations
            - Course management
            - Student enrollments
            - Grade assignment
            - GPA calculation

            Do not generate unrelated Agent, Task, or ExecutionLog
            management modules for a Student Management System.

            DATABASE:

            Use SQLite unless the architecture explicitly specifies
            another database.

            OUTPUT FORMAT:

            Return every file using this exact format:

            FILE: relative/path/to/file.py
            ```python
            # Complete source code
            ```

            For Markdown files:

            FILE: README.md
            ```markdown
            # Documentation
            ```

            IMPORTANT OUTPUT RULES:

            - Put the filename on a separate line.
            - Put the opening code fence on the next line.
            - Put the closing code fence on its own line.
            - Never include source code in the filename.
            - Generate complete files.
            - Do not omit required files.
            - Do not add explanations between file blocks.
            """
        )

    def generate_code(
        self,
        architecture,
        requirements="",
        user_request=""
    ):

        print("\nGenerating application source code...")

        result = self.run(f"""
            IMPLEMENT THE REQUESTED SOFTWARE APPLICATION.

            ORIGINAL USER REQUEST:
            {user_request}

            SOFTWARE REQUIREMENTS:
            {requirements}

            SOFTWARE ARCHITECTURE:
            {architecture}

            IMPORTANT INSTRUCTIONS:

            1. Implement the application described in the
               ORIGINAL USER REQUEST.

            2. Requirements and architecture must support
               the original user request.

            3. Do not generate an unrelated application.

                        4. Generate all required source files, database
               modules, application modules, unit tests,
               requirements.txt and README.md.

            5. Use pytest as the testing framework.

            6. Include all necessary imports in every test file,
               including application classes and pytest.

            7. Complete every test function. Never leave empty
               function bodies or incomplete context managers.

            8. Every pytest.raises() block must contain the
               operation expected to raise the exception.

            9. Generate tests for normal operations, invalid
               inputs, duplicate records and important edge cases.

            10. Include pytest in requirements.txt.

            11. Ensure the generated Python files are syntactically
                valid and internally consistent.

            12. Return every file using the exact FILE format
                specified in your instructions.

            13. Ensure every filename is on its own line.

            14. Ensure every code block has a closing fence.
        """)

        if not result or not isinstance(result, str):

            print("ERROR: No valid code generation response.")

            return "Error: Developer Agent received an invalid response."

        if result.startswith("Error"):

            print(result)

            return result

        print("Code generation response received successfully.")

        print("Generated response length:", len(result))

        return result

    def save_generated_files(self, generated_code):

        print("\nSaving generated project files...")

        if not generated_code or not isinstance(generated_code, str):

            print("Error: No valid code was generated.")

            return 0

        if generated_code.startswith("Error"):

            print(generated_code)

            return 0

        workspace = (
            Path(__file__).resolve().parent.parent / "workspace"
        )

        workspace.mkdir(
            parents=True,
            exist_ok=True
        )

        lines = generated_code.splitlines()

        saved_count = 0

        i = 0

        while i < len(lines):

            current_line = lines[i].strip()

            # Identify the beginning of a file block.
            if not current_line.startswith("FILE:"):

                i += 1

                continue

            # Extract the filename only.
            file_path = current_line[len("FILE:"):].strip()

            i += 1

            # Verify the opening code fence.
            if (
                i >= len(lines)
                or not lines[i].strip().startswith("```")
            ):

                print(
                    f"Skipped malformed file block: {file_path}"
                )

                continue

            # Skip the opening code fence.
            i += 1

            content_lines = []

            # Collect file content until the closing code fence.
            while (
                i < len(lines)
                and lines[i].strip() != "```"
            ):

                content_lines.append(lines[i])

                i += 1

            # Verify that a closing code fence exists.
            if i >= len(lines):

                print(
                    f"Skipped incomplete file block: {file_path}"
                )

                break

            # Skip the closing code fence.
            i += 1

            content = "\n".join(content_lines)

            try:

                relative_path = Path(file_path)

                # Reject absolute paths.
                if relative_path.is_absolute():

                    print(
                        f"Skipped absolute path: {file_path}"
                    )

                    continue

                target_path = (
                    workspace / relative_path
                ).resolve()

                # Prevent writing outside the workspace.
                if not target_path.is_relative_to(
                    workspace.resolve()
                ):

                    print(
                        f"Skipped unsafe path: {file_path}"
                    )

                    continue

                # Reject empty files.
                if not content.strip():

                    print(
                        f"Skipped empty file: {file_path}"
                    )

                    continue

                # Create parent directories if necessary.
                target_path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                # Write the generated source code.
                target_path.write_text(
                    content.strip() + "\n",
                    encoding="utf-8"
                )

                print(f"Created: {relative_path}")

                saved_count += 1

            except (OSError, ValueError) as e:

                print(
                    f"Could not save {file_path}: {e}"
                )

        print(
            f"\nTotal files created: {saved_count}"
        )

        return saved_count