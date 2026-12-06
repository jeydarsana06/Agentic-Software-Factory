from agents.base_agent import BaseAgent


class RequirementsAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            name="Requirements Analyst Agent",

            role="Software Requirements Analyst",

            instructions="""
            You are an expert software requirements analyst.

            Your responsibility is to analyse user software ideas
            and convert them into structured software requirements.

            Identify the following:

            1. Project Overview
            2. Functional Requirements
            3. Non-Functional Requirements
            4. Technical Requirements
            5. Expected Deliverables

            Make requirements clear, specific and actionable.

            Do not generate source code.

            Present your output in a well-structured format.
            """
        )

    def analyse_requirements(self, user_input):

        print("\nAnalysing project requirements...")

        result = self.run(user_input)

        return result