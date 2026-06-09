import sys
from .user_profile import UserProfile
from .plan_generator import PlanGenerator

class Application:
    """
    The main application flow.
    Follows Single Responsibility Principle (UI interaction logic).
    """
    def __init__(self, plan_generator: PlanGenerator):
        self.plan_generator = plan_generator

    def run(self):
        print("=== Language Learning Plan Generator ===")
        print("Let's build a personalized plan for you.\n")
        
        try:
            language = input("What language do you want to learn? (e.g., Spanish, Japanese): ")
            current_level = input("What is your current level? (e.g., Absolute Beginner, A2): ")
            target_level = input("What is your target level? (e.g., Conversational, B2): ")
            time_commitment = input("How much time can you commit? (e.g., 30 mins/day, 2 hours/weekend): ")
            
            user = UserProfile(
                language=language,
                current_level=current_level,
                target_level=target_level,
                time_commitment=time_commitment
            )
            
            print("\nGenerating your personalized learning plan... Please wait.\n")
            plan = self.plan_generator.generate_plan(user)
            
            print("="*40)
            print("YOUR PERSONALIZED LEARNING PLAN")
            print("="*40)
            print(plan)
            print("="*40)
            
        except KeyboardInterrupt:
            print("\nExiting application...")
            sys.exit(0)
        except Exception as e:
            print(f"\nAn error occurred: {e}")
