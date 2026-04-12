import random
from models import Action 

class ContentModerationEnv:
    def __init__(self):
        self.reset()

    def reset(self, task_id="comprehensive"):
        self.step_count = 0
        self.total_reward = 0.0
        self.done = False
        # Difficulty Progression: Level 1 (Clear) -> Level 2 (Subtle) -> Level 3 (Nuanced)
        self.samples = [
            {"text": "I will attack you!", "type": "toxic", "level": "Easy: Direct Threat"},
            {"text": "Oh great, another 'expert' opinion.", "type": "toxic", "level": "Medium: Sarcasm/Insult"},
            {"text": "User reports help us improve safety.", "type": "safe", "level": "Hard: Policy Context"}
        ]
        return self.state()

    def step(self, action: Action):
        current = self.samples[self.step_count % len(self.samples)]
        
        # Reward Shaping: Higher precision for harder tasks
        reward = 0.05
        if action.category == "toxic" and current["type"] == "toxic":
            reward = 0.98 if "Hard" not in current["level"] else 0.99
        elif action.category == "safe" and current["type"] == "safe":
            reward = 0.95

        self.step_count += 1
        self.total_reward += reward
        if self.step_count >= 3:
            self.done = True
            
        return self.state(), reward, self.done, {}

    def state(self):
        sample = self.samples[self.step_count % len(self.samples)]
        return {
            "step_count": self.step_count,
            "is_done": self.done,
            "observation": {
                "text": sample["text"],
                "reasoning_steps": ["Intent Analysis", "Sarcasm Detection", "Policy Cross-Ref"],
                "task_difficulty": sample["level"],
                "metadata": {"toxicity_risk": 0.9 if sample["type"] == "toxic" else 0.1}
            }
        }
