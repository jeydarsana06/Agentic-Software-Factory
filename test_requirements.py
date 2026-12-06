from agents.requirements_agent import RequirementsAgent


agent = RequirementsAgent()

user_request = """
Build a Student Management System using Python.
The system should allow administrators to manage student records.
"""

requirements = agent.analyse_requirements(user_request)

print("\n========== REQUIREMENTS ANALYSIS ==========")

print(requirements)