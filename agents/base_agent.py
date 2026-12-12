import time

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

        self.max_retries = 3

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

        for attempt in range(1, self.max_retries + 1):

            try:

                response = self.client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                if response.text is None:
                    error_message = (
                        f"Error in {self.name}: "
                        "Gemini returned an empty response."
                    )

                    print(error_message)
                    return error_message

                return response.text

            except Exception as e:

                error_message = str(e)

                is_temporary_error = any(
                    code in error_message
                    for code in [
                        "503",
                        "429",
                        "500",
                        "502",
                        "504",
                        "UNAVAILABLE",
                        "RESOURCE_EXHAUSTED",
                        "INTERNAL"
                    ]
                )

                if is_temporary_error and attempt < self.max_retries:

                    wait_time = 3 * (2 ** (attempt - 1))

                    print(
                        f"\nTemporary Gemini API error: {error_message}"
                    )

                    print(
                        f"Retrying {self.name} "
                        f"in {wait_time} seconds "
                        f"(Attempt {attempt + 1}/{self.max_retries})..."
                    )

                    time.sleep(wait_time)

                else:

                    final_error = (
                        f"Error in {self.name}: {error_message}"
                    )

                    print(f"\nAPI/Generation Error: {final_error}")

                    return final_error

        return f"Error in {self.name}: Maximum retry attempts exceeded."
