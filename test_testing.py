from agents.testing_agent import TestingAgent


# ==========================================
# INITIALIZE TESTING AGENT
# ==========================================

testing_agent = TestingAgent()


# ==========================================
# EXECUTE TESTS AND ANALYSE RESULTS
# ==========================================

print("\n========== TESTING AGENT EXECUTION ==========")

report = testing_agent.run_testing()


# ==========================================
# DISPLAY FINAL RESULT
# ==========================================

print("\n========== TESTING AGENT COMPLETED ==========")

if report and not report.startswith("Error:"):
    print("Testing and analysis completed successfully.")
else:
    print("Testing Agent encountered an issue.")
