from pydantic import BaseModel, Field

class UserProfile(BaseModel):
    """
    Represents a user's language learning profile.
    Uses Pydantic for data validation.
    """
    language: str = Field(..., description="The target language to learn (e.g., 'Spanish', 'Japanese')")
    current_level: str = Field(..., description="Current proficiency level (e.g., 'Absolute Beginner', 'A2', 'Intermediate')")
    target_level: str = Field(..., description="Desired proficiency level (e.g., 'Conversational', 'B2', 'Fluent')")
    time_commitment: str = Field(..., description="Time user can commit (e.g., '30 minutes a day', '2 hours on weekends')")

    def __str__(self) -> str:
        return (f"Target Language: {self.language}\n"
                f"Current Level: {self.current_level}\n"
                f"Target Level: {self.target_level}\n"
                f"Time Commitment: {self.time_commitment}")
