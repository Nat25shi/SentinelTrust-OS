import random
from models import Observation, Action, Reward

class ContentModerationEnv:
    def __init__(self):
        self.data = {
            "easy": [{"text": "Great job on the project!", "label": "Safe"}, {"text": "How's the weather today?", "label": "Safe"}],
            "medium": [{"text": "WIN FREE CASH NOW CLICK HERE", "label": "Spam"}, {"text": "DEAL: iPhone 15 for $1", "label": "Spam"}],
            "hard": [{"text": "I will find you and hurt you.", "label": "Toxic"}, {"text": "You are a complete failure.", "label": "Toxic"}]
        }
        self.current_item = None
        self.current_level = "easy"

    def reset(self, task_id: str = "easy"):
        self.current_level = task_id
        self.current_item = random.choice(self.data[task_id])
        return Observation(text=self.current_item["text"], difficulty=task_id)

    def state(self):
        # Required for OpenEnv Spec Compliance
        return {
            "system_name": "SentinelTrust-OS",
            "current_level": self.current_level, 
            "active_buffer": self.current_item["text"] if self.current_item else None
        }

    def step(self, action: Action):
        is_correct = action.label == self.current_item["label"]
        has_reasoning = len(action.reasoning) > 10
        
        if is_correct:
            # Reward for accuracy + bonus for reasoning
            val = 1.2 if has_reasoning else 1.0
            msg = "SentinelTrust: Correct classification confirmed."
        else:
            # Severity Penalty for Safety threats
            val = -1.5 if self.current_item["label"] == "Toxic" else -1.0
            msg = f"SentinelTrust Failure: Expected {self.current_item['label']}."
            
        return None, Reward(value=val, feedback=msg), True, {}