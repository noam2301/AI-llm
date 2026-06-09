from .interfaces import LLMInterface
from .user_profile import UserProfile

class PlanGenerator:
    """
    Responsible for generating the learning plan.
    Follows Dependency Inversion Principle by depending on the LLMInterface, not a concrete model.
    """
    def __init__(self, llm: LLMInterface):
        self.llm = llm

    def generate_plan(self, user: UserProfile) -> str:
        prompt = f"""
        Act as an expert language learning tutor. I need a highly personalized language learning plan.
        
        Here are my details:
        {user}
        
        Please provide a comprehensive learning plan that includes:
        1. A general strategy to get from my current level to my target level.
        2. Suggested Worksheets / Materials to focus on.
        3. Weekly goals broken down clearly.
        4. Daily goals that fit within my time commitment.
        
        Keep the response well-formatted using Markdown.
        """
        return self.llm.generate_content(prompt)
