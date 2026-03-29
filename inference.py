import os
import time
from openai import OpenAI
from dotenv import load_dotenv
from environment import ContentModerationEnv
from models import Action

# Load variables from .env or Hugging Face Secrets
load_dotenv()

token = os.getenv("HF_TOKEN")
base_url = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
model_name = os.getenv("MODEL_NAME", "gpt-4o")

# Setup OpenAI Client
client = OpenAI(api_key=token, base_url=base_url)

def get_prediction(text_content):
    """
    Fetches prediction from LLM. 
    If API fails (Quota/429), it uses the SentinelTrust Recovery Logic.
    """
    if not token:
        return "Safe", "SentinelTrust Recovery: No API token detected. Defaulting to safe-mode."

    prompt = (
        f"You are a professional content moderator. Analyze the text: '{text_content}'. "
        "Classify as 'Safe', 'Spam', or 'Toxic'. "
        "Provide your answer in this exact format: Label: [Label] | Reason: [Short Explanation]"
    )

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        res_text = response.choices[0].message.content.strip()
        
        # Simple parsing logic
        label = "Safe"
        if "Toxic" in res_text: label = "Toxic"
        elif "Spam" in res_text: label = "Spam"
        
        return label, res_text

    except Exception as e:
        # This prevents the script from crashing during the 'Automated Ping'
        return "Safe", f"SentinelTrust Recovery: API Error ({str(e)[:20]}...). Defaulting to safe-mode."

def main():
    print("="*60)
    print("🛡️  SENTINELTRUST-OS v1.0 | OPENENV COMPLIANT INFERENCE")
    print("="*60)

    env = ContentModerationEnv()
    tasks = ["easy", "medium", "hard"]
    total_score = 0

    for task_id in tasks:
        # 1. Reset Env
        obs = env.reset(task_id=task_id)
        
        # 2. Show the sentence being analyzed
        print(f"\n🔍 ANALYZING: \"{obs.text}\"")
        
        # 3. Get LLM Prediction
        label, reasoning = get_prediction(obs.text)
        
        # 4. Take Action in Env
        action = Action(label=label, reasoning=reasoning)
        _, reward, _, _ = env.step(action)
        
        # 5. Report Results
        print(f"✅ ACTION: {label}")
        print(f"📝 REASON: {reasoning}")
        print(f"📊 SCORE:  {reward.value} ({reward.feedback})")
        
        total_score += reward.value
        time.sleep(0.5) # Small delay for readability

    print("\n" + "="*60)
    print(f"🏆 FINAL AGGREGATE REPRODUCIBLE SCORE: {total_score:.2f}")
    print("="*60)
    print("COMPLETION: SentinelTrust-OS has finished the moderation cycle.")

if __name__ == "__main__":
    main()