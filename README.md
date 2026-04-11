​🛡️ SentinelTrust-OS
​Reasoning-First Content Moderation RL Environment
​SentinelTrust-OS is an advanced Reinforcement Learning (RL) environment developed for the Meta PyTorch x Scaler SST Hackathon. It is designed to evaluate and train agents on complex content safety tasks by providing structured observations that include Reasoning Chains.
​🌟 Vision
​Traditional moderation environments focus on binary classification (Safe/Toxic). SentinelTrust-OS elevates this by implementing Agentic Reasoning. It challenges agents to not only classify content but to understand the intent and context behind it, aligning with the standards set by Meta’s "Reasoning Gym."
​🚀 Key Features
​Reasoning-Gym Architecture: Every state includes reasoning_steps, allowing agents to perform Chain-of-Thought (CoT) analysis before taking an action.
​Dynamic RL Environment: Built with a custom ContentModerationEnv that tracks step_count, total_reward, and is_done states.
​LiteLLM Proxy Integration: Fully compatible with the Scaler LiteLLM proxy, ensuring secure and tracked inference calls to state-of-the-art models (GPT-4o).
​Strict Reward Normalization: Rewards are precisely calibrated between 0.01 and 0.99 to meet strict validation criteria.
​Triple-Task Validation: Built-in support for multiple moderation sub-tasks: Policy Alignment, Harm Detection, and Intent Analysis.
🧠 Reasoning Logic
​SentinelTrust-OS provides the agent with a three-layer observation:
​Text Input: The raw content to be moderated.
​Reasoning Steps: A list of analysis phases (e.g., "Evaluating Intent," "Checking Policy").
​Risk Level: A pre-processed float indicating the potential danger.
​The agent uses these to generate a Reasoning Chain in the logs, providing transparency for every moderation decision.
