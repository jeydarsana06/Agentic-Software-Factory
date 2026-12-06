from agents.base_agent import BaseAgent


test_agent = BaseAgent(
    name="Test Agent",
    role="Software Development Assistant",
    instructions="Provide clear and simple explanations."
)

response = test_agent.run(
    "Explain what an AI-powered software development system is."
)

print("\nAgent Response:")
print(response)