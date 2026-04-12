​# 🛡️ SentinelTrust-OS (v1.2.0)
### **Reasoning-First Content Moderation RL Environment**

**SentinelTrust-OS** is an advanced Reinforcement Learning (RL) environment developed for the **Meta PyTorch x Scaler SST Hackathon**. It features **Multi-Stage Reasoning Progression** to evaluate agentic performance in complex safety tasks.

---

## 🚀 Key Features (v1.2.0 Updates)
* **Tiered Difficulty Progression**: Tasks now scale from **Pattern Detection** (Easy) to **Sarcastic Intent** (Medium) and **Nuanced Policy Alignment** (Hard).
* **Reasoning-Gym Architecture**: Every state includes `reasoning_steps` and `metadata`, allowing agents to perform Chain-of-Thought (CoT) analysis.
* **OpenEnv Spec Compliant**: Fully updated `openenv.yaml` and `pyproject.toml` for 100% validator compatibility.
* **Strict Reward Normalization**: Rewards are calibrated between $0.01$ and $0.99$ to ensure stable RL training.

---

## 📂 Architecture
```text
├── server/
│   └── app.py          # FastAPI Server (EntryPoint)
├── environment.py      # Tiered Difficulty Logic & RL State Engine
├── models.py           # Typed Pydantic Schemas (Observation/Action)
├── inference.py        # Validated Reasoning-Chain Evaluation Script
├── openenv.yaml        # Project Metadata & Judge Specs
└── pyproject.toml      # Dependency Management (v1.2.0)
