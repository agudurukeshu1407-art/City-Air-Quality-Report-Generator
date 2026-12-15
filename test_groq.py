import os
from dotenv import load_dotenv
from groq import Groq

# Read API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: GROQ_API_KEY not found in .env")
else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Say hello and confirm the Groq API connection works."
                }
            ],
            max_completion_tokens=150
        )

        print("SUCCESS: Groq API connected!")
        print("\nAI Response:")
        print(response.choices[0].message.content)

    except Exception as e:
        print("Groq API connection failed.")
        print("Error:", str(e))
