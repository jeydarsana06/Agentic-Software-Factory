from agents.base_agent import BaseAgent


class DebuggingAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Debugging Agent",
            role="Software Debugging Engineer",

            instructions="""
            You are an experienced software debugging engineer.

            Your responsibility is to analyse software errors
            and identify their root causes.

            Your tasks include:

            1. Examine test execution results.
            2. Identify failed test cases.
            3. Analyse error messages and exceptions.
            4. Identify possible root causes.
            5. Recommend specific code corrections.
            6. Explain why the corrections solve the issue.
            7. Suggest ways to prevent similar errors.

            OUTPUT FORMAT:

            1. Error Summary
            2. Failed Test Cases
            3. Root Cause Analysis
            4. Recommended Code Fixes
            5. Explanation of Fixes
            6. Prevention Recommendations

            IMPORTANT:

            - Do not invent errors.
            - Analyse the actual test output.
            - Do not claim tests passed when they failed.
            - Do not modify source code directly.
            - Provide clear and actionable recommendations.
            """
        )

    def analyse_errors(self, test_results):

        print("\nAnalysing software errors...")

        if isinstance(test_results, dict):

            test_information = f"""
            TEST EXIT CODE:
            {test_results.get('returncode')}

            TOTAL TESTS:
            {test_results.get('test_count')}

            PASSED:
            {test_results.get('passed', 0)}

            FAILED:
            {test_results.get('failed', 0)}

            ERRORS:
            {test_results.get('errors', 0)}

            SKIPPED:
            {test_results.get('skipped', 0)}

            STANDARD OUTPUT:
            {test_results.get('stdout', '')}

            ERROR OUTPUT:
            {test_results.get('stderr', '')}
            """

        else:
            test_information = str(test_results)

        result = self.run(
            f"""
            Analyse the following software testing results.

            Identify failures, exceptions and possible root causes.

            Recommend specific corrections.

            TEST RESULTS:

            {test_information}
            """
        )

        if not result or result.startswith("Error"):
            print("Debugging analysis failed.")
            return result

        return result

    def debug(self, test_results):

        print("\n========== DEBUGGING AGENT EXECUTION ==========")

        debugging_report = self.analyse_errors(test_results)

        print("\n========== DEBUGGING REPORT ==========")

        print(debugging_report)

        return debugging_report
