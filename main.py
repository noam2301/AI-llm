import os
from dotenv import load_dotenv
from src.models import GeminiModel
from src.plan_generator import PlanGenerator
from src.app import Application

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("NOTE: You need a Gemini API key to run this application.")
        print("Get one at https://aistudio.google.com/app/apikey")
        api_key = input("Please enter your Gemini API Key: ")
        
    try:
        # Dependency Injection setup
        llm = GeminiModel(api_key=api_key)
        plan_generator = PlanGenerator(llm=llm)
        app = Application(plan_generator=plan_generator)
        
        # Run the application
        app.run()
    except Exception as e:
        print(f"Failed to initialize: {e}")

if __name__ == "__main__":
    main()
