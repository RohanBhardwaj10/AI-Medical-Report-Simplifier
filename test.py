import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ OPENAI_API_KEY not found in .env file")
    exit()

print(f"🔑 Key found: {api_key[:8]}...{api_key[-4:]}")

try:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Reply with just: API working!"}],
        max_tokens=10
    )
    print(f"✅ API working! Response: {response.choices[0].message.content.strip()}")

except Exception as e:
    print(f"❌ API call failed: {e}")
