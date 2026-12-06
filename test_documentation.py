from agents.requirements_agent import RequirementsAgent
from agents.architect_agent import ArchitectAgent
from agents.testing_agent import TestingAgent
from agents.documentation_agent import DocumentationAgent


# ==========================================
# STAGE 1: REQUIREMENTS ANALYSIS
# ==========================================

print("\n========== REQUIREMENTS ANALYSIS ==========")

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
# STAGE 2: ARCHITECTURE DESIGN
# ==========================================

print("\n========== ARCHITECTURE DESIGN ==========")

architect_agent = ArchitectAgent()

architecture = architect_agent.design_architecture(
    requirements
)


# ==========================================
# STAGE 3: EXECUTE APPLICATION TESTS
# ==========================================

print("\n========== APPLICATION TESTING ==========")

testing_agent = TestingAgent()

test_results = testing_agent.execute_tests()

combined_results = f"""
TEST EXIT CODE:
{test_results.returncode}

TEST STANDARD OUTPUT:
{test_results.stdout}

TEST ERROR OUTPUT:
{test_results.stderr}
"""


# ==========================================
# STAGE 4: DOCUMENTATION GENERATION
# ==========================================

print("\n========== DOCUMENTATION GENERATION ==========")

documentation_agent = DocumentationAgent()

documentation = documentation_agent.generate_documentation(
    requirements,
    architecture,
    combined_results
)


# ==========================================
# STAGE 5: SAVE DOCUMENTATION
# ==========================================

print("\n========== SAVING DOCUMENTATION ==========")

saved = documentation_agent.save_documentation(
    documentation
)


# ==========================================
# STAGE 6: COMPLETION SUMMARY
# ==========================================

print("\n========== DOCUMENTATION STAGE COMPLETED ==========")

if saved:
    print("Documentation generated and saved successfully.")
else:
    print("Documentation generation failed.")
