from agents.testing_agent import TestingAgent
from agents.debugging_agent import DebuggingAgent


# ==========================================
# STAGE 1: INITIALIZE TESTING AGENT
# ==========================================

testing_agent = TestingAgent()


# ==========================================
# STAGE 2: EXECUTE APPLICATION TESTS
# ==========================================

print("\n========== EXECUTING APPLICATION TESTS ==========")

test_results = testing_agent.execute_tests()


print("\n========== TEST EXECUTION SUMMARY ==========")

print("Exit Code:", test_results.returncode)

print("\nTest Output:")
print(test_results.stdout)

if test_results.stderr:
    print("\nTest Errors:")
    print(test_results.stderr)


# ==========================================
# STAGE 3: PREPARE RESULTS FOR DEBUGGING
# ==========================================

combined_results = f"""
TEST EXIT CODE:
{test_results.returncode}

STANDARD OUTPUT:
{test_results.stdout}

ERROR OUTPUT:
{test_results.stderr}
"""


# ==========================================
# STAGE 4: INITIALIZE DEBUGGING AGENT
# ==========================================

debugging_agent = DebuggingAgent()


# ==========================================
# STAGE 5: ANALYSE TEST RESULTS
# ==========================================

debugging_report = debugging_agent.debug(
    combined_results
)


# ==========================================
# STAGE 6: COMPLETION
# ==========================================

print("\n========== DEBUGGING STAGE COMPLETED ==========")

if debugging_report and not debugging_report.startswith("Error:"):
    print("Debugging analysis completed successfully.")
else:
    print("Debugging Agent encountered an issue.")
