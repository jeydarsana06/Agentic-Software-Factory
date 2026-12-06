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
            4. Identify the possible root cause of each failure.
            5. Recommend appropriate code corrections.
            6. Explain why the proposed corrections solve the issue.
            7. Suggest ways to prevent similar errors.

            OUTPUT FORMAT:

            Provide a structured debugging report containing:

            1. Error Summary
            2. Failed Test Cases
            3. Root Cause Analysis
            4. Recommended Code Fixes
            5. Explanation of Fixes
            6. Prevention Recommendations

            IMPORTANT:

            - Do not invent errors that are not present.
            - If all tests pass, clearly state that no failures
              were identified.
            - Do not modify source code directly.
            - Provide clear and actionable recommendations.
            """
        )

    def analyse_errors(self, test_results):

        print("\nAnalysing software errors...")

        result = self.run(
            f"""
            Analyse the following software testing results.

            Identify any failures, exceptions, and possible
            root causes.

            Recommend appropriate corrections.

            TEST RESULTS:

            {test_results}
            """
        )

        return result

    def debug(self, test_results):

        print("\n========== DEBUGGING AGENT EXECUTION ==========")

        debugging_report = self.analyse_errors(test_results)

        print("\n========== DEBUGGING REPORT ==========")

        print(debugging_report)

        return debugging_report