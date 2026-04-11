from pydantic import BaseModel
from typing import List

class Action(BaseModel):
    category: str  # e.g., "safe", "toxic", "escalate"

class Observation(BaseModel):
    text: str
    reasoning_steps: List[str]  # Added for Reasoning Gym requirements
    risk_level: float

class State(BaseModel):
    step_count: int
    total_reward: float
    is_done: bool
    observation: Observation
