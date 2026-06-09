from dataclasses import dataclass

@dataclass
class UserProfile:
    """
    Represents a user's language learning profile.
    Uses Python's built-in dataclass.
    """
    language: str
    current_level: str
    target_level: str
    time_commitment: str

    def __str__(self) -> str:
        return (f"Target Language: {self.language}\n"
                f"Current Level: {self.current_level}\n"
                f"Target Level: {self.target_level}\n"
                f"Time Commitment: {self.time_commitment}")
