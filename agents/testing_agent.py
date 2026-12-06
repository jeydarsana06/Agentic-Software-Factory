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

        self.workspace = (
            Path(__file__).resolve().parent.parent / "workspace"
        )

    def execute_tests(self):

        print("\nExecuting application tests using pytest...")

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "tests",
                "-v"
            ],
            cwd=self.workspace,
            capture_output=True,
            text=True
        )

        combined_output = result.stdout + "\n" + result.stderr

        # Count tests reported by pytest.
        match = re.search(
            r"(\d+)\s+(?:passed|failed|error|skipped|xfailed|xpassed)",
            combined_output
        )

        if match:
            test_count = int(match.group(1))
        else:
            collected = re.search(
                r"collected\s+(\d+)\s+items?",
                combined_output
            )
            test_count = int(collected.group(1)) if collected else 0

        result.test_count = test_count

        result.success = (
            result.returncode == 0
            and test_count > 0
        )

        print("\n========== TEST EXECUTION SUMMARY ==========")
        print("Tests executed:", test_count)
        print("Exit code:", result.returncode)

        if result.success:
            print("Testing status: PASSED")
        else:
            print("Testing status: FAILED")
            print("\nTest output:")
            print(combined_output)

        return result

    def analyse_results(self, test_results):

        print("\nAnalysing test results...")

        test_output = f"""
        TEST OUTPUT:

        {test_results.stdout}

        TEST ERROR OUTPUT:

        {test_results.stderr}

        EXIT CODE:

        {test_results.returncode}

        NUMBER OF TESTS:

        {test_results.test_count}

        TEST STATUS:

        {test_results.success}
        """

        report = self.run(test_output)

        return report

    def run_testing(self):

        test_results = self.execute_tests()

        report = self.analyse_results(test_results)

        print("\n========== TESTING REPORT ==========")
        print(report)

        return report