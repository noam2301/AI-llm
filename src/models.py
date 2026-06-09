import os
from google import genai
from .interfaces import LLMInterface

class GeminiModel(LLMInterface):
    """
    Concrete implementation of LLMInterface using Google's Gemini model.
    Follows Liskov Substitution Principle.
    """
    def __init__(self, api_key: str = None, model_name: str = 'gemini-2.5-flash'):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("API key must be provided or set in GEMINI_API_KEY environment variable")
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = model_name

    def generate_content(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
        )
        return response.text
