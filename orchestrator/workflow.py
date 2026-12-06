import shutil
from pathlib import Path

from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent
from agents.documentation_agent import DocumentationAgent


class SoftwareFactoryOrchestrator:

    def __init__(self):

        print("\nInitializing Agentic Software Factory...")

        self.requirements_agent = RequirementsAgent()
        self.architect_agent = ArchitectAgent()
        self.developer_agent = DeveloperAgent()
        self.testing_agent = TestingAgent()
        self.debugging_agent = DebuggingAgent()
        self.documentation_agent = DocumentationAgent()

        self.workspace = (
            Path(__file__).resolve().parent.parent / "workspace"
        )

        print("\nAll agents initialized successfully!")

    def format_test_results(self, test_results):

        return f"""
        TEST EXIT CODE:
        {test_results.returncode}

        TEST COUNT:
        {test_results.test_count}

        TEST SUCCESS:
        {test_results.success}

        STANDARD OUTPUT:
        {test_results.stdout}

        ERROR OUTPUT:
        {test_results.stderr}
        """

    def run_workflow(self, user_request):

        print("\n========================================")
        print("     AGENTIC SOFTWARE FACTORY")
        print("========================================")

        # STAGE 1: REQUIREMENTS ANALYSIS

        print("\nSTAGE 1: REQUIREMENTS ANALYSIS")

        requirements = self.requirements_agent.analyse_requirements(
            user_request
        )

        if not requirements or requirements.startswith("Error"):
            print("Requirements analysis failed.")
            return False

        # STAGE 2: ARCHITECTURE DESIGN

        print("\nSTAGE 2: SOFTWARE ARCHITECTURE")

        architecture = self.architect_agent.design_architecture(
            requirements
        )

        if not architecture or architecture.startswith("Error"):
            print("Architecture design failed.")
            return False

        # STAGE 3: CLEAN PREVIOUS WORKSPACE

        print("\nPreparing workspace...")

        self.workspace.mkdir(parents=True, exist_ok=True)

        for item in self.workspace.iterdir():

            if item.is_dir():
                shutil.rmtree(item)

            else:
                item.unlink()

        print("Previous generated files cleared.")

        # STAGE 4: CODE GENERATION

        print("\nSTAGE 4: CODE GENERATION")

        generated_code = self.developer_agent.generate_code(
            architecture,
            requirements,
            user_request
        )

        if not generated_code or generated_code.startswith("Error"):
            print("Code generation failed.")
            return False

        saved_count = self.developer_agent.save_generated_files(
            generated_code
        )

        if saved_count == 0:
            print("No project files were generated.")
            return False

        # STAGE 5: APPLICATION TESTING

        print("\nSTAGE 5: APPLICATION TESTING")

        test_results = self.testing_agent.execute_tests()

        max_debug_attempts = 1
        attempt = 0

        # STAGE 6: DEBUGGING AND RETESTING

        while not test_results.success and attempt < max_debug_attempts:

            attempt += 1

            print(f"\nSTAGE 6: DEBUGGING ATTEMPT {attempt}")

            combined_results = self.format_test_results(
                test_results
            )

            debugging_report = self.debugging_agent.debug(
                combined_results
            )

            if not debugging_report or debugging_report.startswith("Error"):
                print("Debugging analysis failed.")
                return False

            print("\nRequesting Developer Agent to address the issues...")

            updated_architecture = f"""
            ORIGINAL SOFTWARE ARCHITECTURE:

            {architecture}

            DEBUGGING REPORT:

            {debugging_report}

            Improve the application to address the identified
            test failures. Preserve all working functionality.
            """

            updated_code = self.developer_agent.generate_code(
                updated_architecture,
                requirements,
                user_request
            )

            if not updated_code or updated_code.startswith("Error"):
                print("Updated code generation failed.")
                return False

            updated_saved_count = self.developer_agent.save_generated_files(
                updated_code
            )

            if updated_saved_count == 0:
                print("Updated files could not be saved.")
                return False

            print("\nRetesting application...")

            test_results = self.testing_agent.execute_tests()

        # STAGE 7: FINAL TEST VERIFICATION

        if not test_results.success:

            print("\nApplication testing failed.")

            print("Tests executed:", test_results.test_count)
            print("Exit code:", test_results.returncode)

            print("\nPlease review the test failures.")

            return False

        print("\nAll application tests passed successfully!")

        # STAGE 8: DOCUMENTATION

        print("\nSTAGE 8: DOCUMENTATION GENERATION")

        combined_results = self.format_test_results(
            test_results
        )

        documentation = self.documentation_agent.generate_documentation(
            requirements,
            architecture,
            combined_results
        )

        if not documentation or documentation.startswith("Error"):
            print("Documentation generation failed.")
            return False

        saved = self.documentation_agent.save_documentation(
            documentation
        )

        if not saved:
            print("Documentation could not be saved.")
            return False

        # FINAL SUMMARY

        print("\n========================================")
        print("     SOFTWARE FACTORY COMPLETED")
        print("========================================")

        print("\nProject development completed successfully.")

        print("Requirements Analysis : Completed")
        print("Architecture Design   : Completed")
        print("Code Generation       : Completed")
        print("Application Testing   : Passed")
        print("Documentation         : Generated")

        print("\nTests executed:", test_results.test_count)

        print("\nGenerated files:")
        print("workspace/")

        print("\nDocumentation:")
        print("documentation/project_documentation.md")

        return True