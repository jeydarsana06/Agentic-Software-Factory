import re
import time
from datetime import datetime
from pathlib import Path

from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent
from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent
from agents.documentation_agent import DocumentationAgent

from orchestrator.report_generator import ExecutionReportGenerator


class SoftwareFactoryOrchestrator:

    def __init__(self):

        print("\nInitializing Agentic Software Factory...")

        self.requirements_agent = RequirementsAgent()
        self.architect_agent = ArchitectAgent()
        self.developer_agent = DeveloperAgent()
        self.testing_agent = TestingAgent()
        self.debugging_agent = DebuggingAgent()
        self.documentation_agent = DocumentationAgent()

        self.project_root = Path(__file__).resolve().parent.parent

        self.generated_projects_dir = (
            self.project_root / "generated_projects"
        )

        self.generated_projects_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.reports_dir = self.project_root / "reports"

        self.report_generator = ExecutionReportGenerator(
            self.reports_dir
        )

        print("\nAll agents initialized successfully!")

    @staticmethod
    def create_project_name(user_request):

        name = user_request.lower()

        name = re.sub(
            r"[^a-z0-9]+",
            "_",
            name
        ).strip("_")

        name = name[:40] or "generated_project"

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        return f"{name}_{timestamp}"

    @staticmethod
    def format_test_results(test_results):

        return f"""
TEST EXIT CODE:
{test_results.get("returncode", "Unknown")}

TEST COUNT:
{test_results.get("test_count", 0)}

PASSED:
{test_results.get("passed", 0)}

FAILED:
{test_results.get("failed", 0)}

ERRORS:
{test_results.get("errors", 0)}

SKIPPED:
{test_results.get("skipped", 0)}

TEST SUCCESS:
{test_results.get("success", False)}

STANDARD OUTPUT:
{test_results.get("stdout", "")}

ERROR OUTPUT:
{test_results.get("stderr", "")}
"""

    def execute_tests_safely(self, project_directory):

        try:

            return self.testing_agent.execute_tests(
                project_directory
            )

        except (FileNotFoundError, OSError) as error:

            print("\nTest execution could not be completed.")
            print(error)

            return {
                "returncode": -1,
                "test_count": 0,
                "passed": 0,
                "failed": 0,
                "errors": 1,
                "skipped": 0,
                "success": False,
                "stdout": "",
                "stderr": str(error)
            }

    @staticmethod
    def run_timed_stage(stage_name, operation, stage_records):

        start = time.perf_counter()
        status = "Completed"

        try:

            result = operation()

            if result is False:
                status = "Failed"

            elif isinstance(result, str):

                if not result.strip() or result.startswith("Error"):
                    status = "Failed"

            elif isinstance(result, dict):

                if result.get("success") is False:
                    status = "Completed - issues found"

            return result

        except Exception:

            status = "Failed"
            raise

        finally:

            duration = time.perf_counter() - start

            stage_records.append({
                "name": stage_name,
                "status": status,
                "duration_seconds": round(duration, 2)
            })

            print(
                f"\n[{stage_name}] "
                f"{status} - {duration:.2f} seconds"
            )

    def collect_generated_files(self, project_directory):

        if not project_directory or not project_directory.exists():
            return []

        generated_files = []

        for file_path in project_directory.rglob("*"):

            if not file_path.is_file():
                continue

            if (
                "__pycache__" in file_path.parts
                or ".pytest_cache" in file_path.parts
                or file_path.suffix == ".pyc"
            ):
                continue

            generated_files.append(
                str(file_path.relative_to(project_directory))
            )

        return sorted(generated_files)

    def generate_execution_report(
        self,
        report_data,
        start_time,
        final_status
    ):

        end_time = datetime.now()

        report_data["end_time"] = end_time.isoformat()

        report_data["total_duration_seconds"] = round(
            time.perf_counter() - start_time,
            2
        )

        report_data["final_status"] = final_status

        try:

            report_paths = self.report_generator.generate_report(
                report_data
            )

            print("\n========================================")
            print("       EXECUTION REPORT GENERATED")
            print("========================================")

            print("\nMarkdown Report:")
            print(report_paths["markdown"])

            print("\nJSON Report:")
            print(report_paths["json"])

        except Exception as error:

            print("\nWARNING: Could not generate execution report.")
            print(error)

    def run_workflow(self, user_request):

        if not isinstance(user_request, str) or not user_request.strip():

            print("\nPlease enter a valid project idea.")
            return False

        user_request = user_request.strip()

        start_time = time.perf_counter()
        start_datetime = datetime.now()

        stage_records = []

        project_name = "generated_project"
        project_directory = None

        test_results = {
            "test_count": 0,
            "passed": 0,
            "failed": 0,
            "errors": 0,
            "skipped": 0,
            "success": False
        }

        report_data = {
            "project_name": project_name,
            "user_request": user_request,
            "start_time": start_datetime.isoformat(),
            "end_time": None,
            "total_duration_seconds": 0,
            "final_status": "In Progress",
            "stages": stage_records,
            "files_generated": 0,
            "generated_files": [],
            "debugging_attempts": 0,
            "tests_executed": 0,
            "tests_passed": 0,
            "tests_failed": 0,
            "test_errors": 0,
            "tests_skipped": 0,
            "notes": "Workflow execution started."
        }

        final_status = "Failed"

        print("\n========================================")
        print("     AGENTIC SOFTWARE FACTORY")
        print("========================================")

        try:

            # STAGE 1: REQUIREMENTS ANALYSIS

            print("\nSTAGE 1: REQUIREMENTS ANALYSIS")

            requirements = self.run_timed_stage(
                "Requirements Analysis",
                lambda: self.requirements_agent.analyse_requirements(
                    user_request
                ),
                stage_records
            )

            if not requirements or requirements.startswith("Error"):

                print("Requirements analysis failed.")
                report_data["notes"] = "Requirements analysis failed."
                return False

            print("Requirements analysis completed.")

            # STAGE 2: ARCHITECTURE DESIGN

            print("\nSTAGE 2: SOFTWARE ARCHITECTURE")

            architecture = self.run_timed_stage(
                "Architecture Design",
                lambda: self.architect_agent.design_architecture(
                    requirements
                ),
                stage_records
            )

            if not architecture or architecture.startswith("Error"):

                print("Architecture design failed.")
                report_data["notes"] = "Architecture design failed."
                return False

            print("Architecture design completed.")

            # STAGE 3: PROJECT DIRECTORY PREPARATION

            print("\nSTAGE 3: PROJECT DIRECTORY PREPARATION")

            project_name = self.create_project_name(user_request)

            report_data["project_name"] = project_name

            project_directory = (
                self.generated_projects_dir / project_name
            )

            def create_project_directory():

                project_directory.mkdir(
                    parents=True,
                    exist_ok=False
                )

                return True

            try:

                self.run_timed_stage(
                    "Project Directory Preparation",
                    create_project_directory,
                    stage_records
                )

            except OSError as error:

                print("Could not create project directory:", error)
                report_data["notes"] = str(error)
                return False

            print("Project directory created:")
            print(project_directory)

            # STAGE 4: CODE GENERATION

            print("\nSTAGE 4: CODE GENERATION")

            def generate_and_save_code():

                generated_code = self.developer_agent.generate_code(
                    architecture,
                    requirements,
                    user_request
                )

                if (
                    not generated_code
                    or generated_code.startswith("Error")
                ):
                    return None

                saved_count = self.developer_agent.save_generated_files(
                    generated_code,
                    project_directory
                )

                return {
                    "saved_count": saved_count
                }

            generation_result = self.run_timed_stage(
                "Code Generation",
                generate_and_save_code,
                stage_records
            )

            if (
                not generation_result
                or generation_result["saved_count"] == 0
            ):

                print("Code generation failed.")
                report_data["notes"] = "No project files were generated."
                return False

            saved_count = generation_result["saved_count"]

            report_data["files_generated"] = saved_count

            print("Generated files saved:", saved_count)

            # STAGE 5: APPLICATION TESTING

            print("\nSTAGE 5: APPLICATION TESTING")

            test_results = self.run_timed_stage(
                "Application Testing",
                lambda: self.execute_tests_safely(
                    project_directory
                ),
                stage_records
            )

            # STAGE 6: DEBUGGING AND RETESTING

            max_debug_attempts = 1
            attempt = 0

            def debug_and_retest():

                nonlocal test_results, attempt

                while (
                    not test_results.get("success", False)
                    and attempt < max_debug_attempts
                ):

                    attempt += 1

                    print(
                        f"\nSTAGE 6: DEBUGGING ATTEMPT {attempt}"
                    )

                    debugging_report = self.debugging_agent.debug(
                        test_results
                    )

                    if (
                        not debugging_report
                        or not isinstance(debugging_report, str)
                        or debugging_report.startswith("Error")
                    ):

                        print("Debugging analysis failed.")
                        break

                    print(
                        "\nRequesting Developer Agent "
                        "to address the issues..."
                    )

                    updated_architecture = f"""
ORIGINAL SOFTWARE ARCHITECTURE:

{architecture}

DEBUGGING REPORT:

{debugging_report}

IMPORTANT:

- Correct the identified test failures.
- Preserve all existing working functionality.
- Return complete source files for every file being changed.
- Use the exact FILE output format.
- Do not replace the requested application with another application.
"""

                    updated_code = self.developer_agent.generate_code(
                        updated_architecture,
                        requirements,
                        user_request
                    )

                    if (
                        not updated_code
                        or updated_code.startswith("Error")
                    ):

                        print("Updated code generation failed.")
                        break

                    updated_saved_count = (
                        self.developer_agent.save_generated_files(
                            updated_code,
                            project_directory,
                            overwrite=True
                        )
                    )

                    if updated_saved_count == 0:

                        print("No updated files could be saved.")
                        break

                    print("\nRetesting application...")

                    test_results = self.execute_tests_safely(
                        project_directory
                    )

                return test_results

            if not test_results.get("success", False):

                test_results = self.run_timed_stage(
                    "Debugging and Retesting",
                    debug_and_retest,
                    stage_records
                )

            report_data["debugging_attempts"] = attempt

            # UPDATE TEST STATISTICS

            report_data["tests_executed"] = test_results.get(
                "test_count", 0
            )

            report_data["tests_passed"] = test_results.get(
                "passed", 0
            )

            report_data["tests_failed"] = test_results.get(
                "failed", 0
            )

            report_data["test_errors"] = test_results.get(
                "errors", 0
            )

            report_data["tests_skipped"] = test_results.get(
                "skipped", 0
            )

            # STAGE 7: FINAL TEST VERIFICATION

            if not test_results.get("success", False):

                print("\nApplication testing failed.")

                print(
                    "Tests executed:",
                    test_results.get("test_count", 0)
                )

                print(
                    "Exit code:",
                    test_results.get("returncode", -1)
                )

                print("\nPlease review the test output.")

                print("\nGenerated project has been preserved at:")
                print(project_directory)

                report_data["notes"] = (
                    "Application testing failed. "
                    "Generated project has been preserved."
                )

                return False

            print("\nAll application tests passed successfully!")

            # STAGE 8: DOCUMENTATION GENERATION

            print("\nSTAGE 8: DOCUMENTATION GENERATION")

            def generate_and_save_documentation():

                combined_results = self.format_test_results(
                    test_results
                )

                documentation = (
                    self.documentation_agent.generate_documentation(
                        requirements,
                        architecture,
                        combined_results
                    )
                )

                if (
                    not documentation
                    or documentation.startswith("Error")
                ):
                    return False

                return self.documentation_agent.save_documentation(
                    documentation,
                    project_directory
                )

            saved = self.run_timed_stage(
                "Documentation Generation",
                generate_and_save_documentation,
                stage_records
            )

            if not saved:

                print("Documentation generation failed.")
                print("The generated application has been preserved.")
                print(project_directory)

                report_data["notes"] = (
                    "Documentation generation failed. "
                    "Generated application has been preserved."
                )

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
            print("Documentation         : Saved")

            print("\nTEST SUMMARY")

            print(
                "Tests executed:",
                test_results.get("test_count", 0)
            )

            print(
                "Tests passed:",
                test_results.get("passed", 0)
            )

            print(
                "Tests failed:",
                test_results.get("failed", 0)
            )

            print("\nGENERATED PROJECT:")
            print(project_directory)

            print("\nDOCUMENTATION:")
            print(
                project_directory
                / "documentation"
                / "project_documentation.md"
            )

            report_data["notes"] = (
                "All workflow stages completed successfully."
            )

            final_status = "Success"

            return True

        except Exception as error:

            report_data["notes"] = (
                f"Unexpected workflow error: {str(error)}"
            )

            print("\nWorkflow encountered an unexpected error:")
            print(error)

            return False

        finally:

            report_data["generated_files"] = (
                self.collect_generated_files(project_directory)
            )

            report_data["files_generated"] = len(
                report_data["generated_files"]
            )

            self.generate_execution_report(
                report_data,
                start_time,
                final_status
            )
