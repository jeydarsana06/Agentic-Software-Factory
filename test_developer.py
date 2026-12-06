from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.developer_agent import DeveloperAgent


# ==========================================
# STAGE 1: REQUIREMENTS ANALYSIS
# ==========================================

requirements_agent = RequirementsAgent()

user_request = """
Build a Student Management System using Python.

The system should allow administrators to:
1. Add, view, update and delete student records.
2. Manage courses.
3. Enroll students in courses.
4. Assign grades to students.
5. Calculate student GPA.
"""

requirements = requirements_agent.analyse_requirements(
    user_request
)


# ==========================================
# STAGE 2: SOFTWARE ARCHITECTURE DESIGN
# ==========================================

architect_agent = ArchitectAgent()

architecture = architect_agent.design_architecture(
    requirements
)


# ==========================================
# STAGE 3: CODE GENERATION
# ==========================================

developer_agent = DeveloperAgent()

generated_code = developer_agent.generate_code(
    architecture
)


# ==========================================
# STAGE 4: CHECK DEVELOPER AGENT RESPONSE
# ==========================================

print("\n========== DEVELOPER AGENT RESPONSE CHECK ==========")

print("Response type:", type(generated_code))

if isinstance(generated_code, str):

    print("Response length:", len(generated_code))

else:

    print("Response length: Not a string")


print("\n========== RESPONSE PREVIEW ==========")

print(str(generated_code)[:1000])


# ==========================================
# STAGE 5: SAVE GENERATED PROJECT FILES
# ==========================================

print("\n========== SAVING GENERATED FILES ==========")

developer_agent.save_generated_files(
    generated_code
)


print("\n========== DEVELOPMENT STAGE COMPLETED ==========")