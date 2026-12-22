import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API Key kaha hai bhai!")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120b"
role = "user"
content = "Do you know Virat Kohli?"

message = {
    "role": role,
    "content": content
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content
print(answer)