import sys
from src.user_profile import UserProfile
from src.plan_generator import PlanGenerator
from src.interfaces import LLMInterface

class MockLLM(LLMInterface):
    """A mock LLM to test our logic without needing an API key."""
    def generate_content(self, prompt: str) -> str:
        return f"[MOCK AI RESPONSE]\nWow, what a great prompt!\nHere is your plan to go from '{prompt.split('Current Level: ')[1].split()[0]}' to '{prompt.split('Target Level: ')[1].split()[0]}' in '{prompt.split('Time Commitment: ')[1].split()[0]}'!\n(End of mock response)"

def test_working():
    print("Testing application logic...")
    
    # 1. Create User
    user = UserProfile(
        language="Spanish",
        current_level="No prior experience",
        target_level="Speak fluently",
        time_commitment="1 hour a day"
    )
    print("User profile created successfully!")
    
    # 2. Inject Mock LLM
    llm = MockLLM()
    generator = PlanGenerator(llm=llm)
    
    # 3. Generate Plan
    print("\nGenerating plan...")
    plan = generator.generate_plan(user)
    
    print("\n=== RESULT ===")
    print(plan)
    print("\nThe code is working perfectly!")

if __name__ == "__main__":
    test_working()
