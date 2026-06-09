# Language Learning Plan Generator

An AI-powered command-line application that builds personalized language learning plans, complete with worksheets, weekly goals, and daily goals. The plan is tailored to the user's current level, target level, and available time commitment.

## Technologies Used
- Python 3
- Google Gemini API (`google-genai`)
- Pydantic (for data validation)

## SOLID Principles Applied

This project is built using SOLID design principles to ensure maintainability and scalability:

1. **Single Responsibility Principle (SRP)**:
   - `UserProfile`: Only responsible for holding and validating user data.
   - `Application`: Only responsible for interacting with the user via CLI.
   - `PlanGenerator`: Only responsible for constructing the prompt and calling the LLM.
2. **Open/Closed Principle (OCP)**:
   - `LLMInterface` allows adding new AI models (e.g., OpenAI, Anthropic) without modifying existing application logic.
3. **Liskov Substitution Principle (LSP)**:
   - `GeminiModel` implements `LLMInterface` and can be substituted anywhere `LLMInterface` is expected.
4. **Interface Segregation Principle (ISP)**:
   - `LLMInterface` provides a focused `generate_content` method specifically for text generation, keeping the contract small.
5. **Dependency Inversion Principle (DIP)**:
   - `PlanGenerator` depends on the `LLMInterface` abstraction, not the concrete `GeminiModel`.
   - Dependencies are injected at the top level in `main.py`.

## Setup

1. Clone or download the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
4. (Optional) Create a `.env` file in the root directory and add your key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Running the App

```bash
python main.py
```
Follow the interactive prompts to generate your customized learning plan!
