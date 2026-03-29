from pydantic import BaseModel

class Observation(BaseModel):
    text: str
    difficulty: str

class Action(BaseModel):
    label: str  # Must be 'Safe', 'Spam', or 'Toxic'
    reasoning: str

class Reward(BaseModel):
    value: float
    feedback: str