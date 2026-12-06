from google import genai
from config import GEMINI_API_KEY


class BaseAgent:

    def __init__(self, name, role, instructions):

        self.name = name
        self.role = role
        self.instructions = instructions

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        print(f"{self.name} initialized successfully!")

    def run(self, task):

        print(f"\n[{self.name}] Working...")

        prompt = f"""
        You are an AI agent in an Agentic Software Factory.

        Your role:
        {self.role}

        Your instructions:
        {self.instructions}

        Your assigned task:
        {task}

        Complete your assigned task carefully.
        """

        try:

            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            # Check whether Gemini returned a valid response
            if response.text is None:
                return "Error: Gemini returned an empty response."

            return response.text

        except Exception as e:

            return f"Error in {self.name}: {str(e)}"