# 🛡️ SentinelTrust-OS

## Project Overview
SentinelTrust-OS is a high-fidelity environment built on the **OpenEnv** framework. It simulates a real-world content moderation pipeline where agents are graded not only on classification accuracy but on the quality of their reasoning.

## Key Features
- **Reasoning-Aware Rewards**: Incentivizes agents to justify moderation actions.
- **Severity-Based Penalty**: Critical safety failures (Toxic) carry higher weight than Spam.
- **Spec Compliance**: Fully compliant with Pydantic typing and Dockerized deployment.

## Evaluation
Run the baseline with:
```bash
python inference.py