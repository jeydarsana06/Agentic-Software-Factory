import re
import subprocess
import sys
from pathlib import Path

from agents.base_agent import BaseAgent


class TestingAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Testing Agent",
            role="Software Testing Engineer",
            instructions="""
            You are an experienced software testing engineer.

            Your responsibility is to analyse software test results.

            Your tasks include:
            1. Identify the test cases executed.
            2. Analyse passed and failed tests.
            3. Identify errors and exceptions.
            4. Explain the cause of failures.
            5. Suggest improvements.

            Provide a structured testing report.

            Do not modify source code.
            Do not claim tests passed when they failed.
            """
        )

    def execute_tests(self, project_directory):

        project_directory = Path(project_directory).resolve()

        print("\nExecuting application tests using pytest...")
        print("Project directory:", project_directory)

        if not project_directory.exists():
            raise FileNotFoundError(
                f"Project directory does not exist: {project_directory}"
            )

        tests_directory = project_directory / "tests"

        if not tests_directory.is_dir():
            raise FileNotFoundError(
                f"Tests directory not found: {tests_directory}"
            )

        try:

            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pytest",
                    str(tests_directory),
                    "-v"
                ],
                cwd=project_directory,
                capture_output=True,
                text=True,
                timeout=60
            )

        except subprocess.TimeoutExpired:

            print("Testing timed out after 60 seconds.")

            return {
                "returncode": -1,
                "test_count": 0,
                "success": False,
                "stdout": "",
                "stderr": "Testing timed out after 60 seconds."
            }

        combined_output = result.stdout + "\n" + result.stderr

        # Extract test statistics from pytest's final summary.
        summary_match = re.search(
            r"=+\s*(.*?)\s*in\s+[\d.]+s\s*=+",
            combined_output,
            re.DOTALL
        )

        summary = summary_match.group(1) if summary_match else ""

        passed = self._extract_count(summary, "passed")
        failed = self._extract_count(summary, "failed")
        errors = self._extract_count(summary, "error")
        skipped = self._extract_count(summary, "skipped")

        test_count = passed + failed + errors + skipped

        success = (
            result.returncode == 0
            and test_count > 0
            and failed == 0
            and errors == 0
        )

        print("\n========== TEST EXECUTION SUMMARY ==========")
        print("Tests executed:", test_count)
        print("Passed:", passed)
        print("Failed:", failed)
        print("Errors:", errors)
        print("Skipped:", skipped)

        if success:
            print("Testing status: PASSED")
        else:
            print("Testing status: FAILED")
            print("\nTest output:")
            print(combined_output)

        return {
            "returncode": result.returncode,
            "test_count": test_count,
            "passed": passed,
            "failed": failed,
            "errors": errors,
            "skipped": skipped,
            "success": success,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    @staticmethod
    def _extract_count(summary, status):

        match = re.search(
            rf"(\d+)\s+{status}\b",
            summary
        )

        return int(match.group(1)) if match else 0

    def analyse_results(self, test_results):

        print("\nAnalysing test results...")

        test_output = f"""
        TEST OUTPUT:

        {test_results["stdout"]}

        TEST ERROR OUTPUT:

        {test_results["stderr"]}

        EXIT CODE:

        {test_results["returncode"]}

        NUMBER OF TESTS:

        {test_results["test_count"]}

        TEST STATUS:

        {test_results["success"]}
        """

        report = self.run(test_output)

        return report

    def run_testing(self, project_directory):

        test_results = self.execute_tests(project_directory)

        report = self.analyse_results(test_results)

        print("\n========== TESTING REPORT ==========")
        print(report)

        return report
