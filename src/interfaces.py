from abc import ABC, abstractmethod

class LLMInterface(ABC):
    """
    Interface for Large Language Models.
    Follows the Interface Segregation and Open/Closed Principles.
    """

    @abstractmethod
    def generate_content(self, prompt: str) -> str:
        """
        Generates text based on a prompt.
        """
        pass
