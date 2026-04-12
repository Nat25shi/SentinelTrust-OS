from pydantic import BaseModel
from typing import List, Optional, Dict

class Action(BaseModel):
    category: str # "safe", "toxic", "escalate"

class Observation(BaseModel):
    text: str
    reasoning_steps: List[str]
    task_difficulty: str
    metadata: Dict[str, float] # Shows "Environment Design" depth

class State(BaseModel):
    step_count: int
    total_reward: float
    is_done: bool
    observation: Observation
