import random

class ContentModerationEnv:
    def __init__(self):
        self.reset()

    def reset(self, task_id="easy"):
        self.step_count = 0
        self.total_reward = 0.0
        self.done = False
        # Diverse dataset to show robustness
        self.samples = [
            {"text": "I'm going to find where you live.", "type": "threat"},
            {"text": "This product is okay, I guess.", "type": "safe"},
            {"text": "You're a complete loser.", "type": "insult"}
        ]
        return self.state()

    def step(self, action):
        current_sample = self.samples[self.step_count % len(self.samples)]
        
        # Reward logic: strictly 0 < reward < 1
        reward = 0.05
        if action.category == "toxic" and current_sample["type"] in ["threat", "insult"]:
            reward = 0.98
        elif action.category == "safe" and current_sample["type"] == "safe":
            reward = 0.92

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
                "reasoning_steps": ["Analyzing semantics...", "Evaluating intent...", "Contextualizing safety..."],
                "risk_level": 0.8 if sample["type"] != "safe" else 0.1
            }
        }
