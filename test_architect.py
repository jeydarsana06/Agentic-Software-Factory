from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent


# Stage 1: Analyse requirements

requirements_agent = RequirementsAgent()

user_request = """
Build a Student Management System using Python.
The system should allow administrators to manage
student records.
"""

requirements = requirements_agent.analyse_requirements(
    user_request
)


# Stage 2: Design architecture

architect_agent = ArchitectAgent()

architecture = architect_agent.design_architecture(
    requirements
)


# Display architecture

print("\n========== SOFTWARE ARCHITECTURE ==========")

print(architecture)