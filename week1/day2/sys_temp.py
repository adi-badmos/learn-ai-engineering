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
content = "Suggest a name for my AI company."

message_system = {
    "role": "system",
    "content": "You are a brand manager who suggests names for my AI company. Name should be in one word."
}

message = {
    "role": role,
    "content": content
}

messages = [message_system, message]

# By default temperature is 0, i.e. safe
# Range of temperature is [0, 2]
response = client.chat.completions.create(model=model, messages=messages, temperature=2)
answer = response.choices[0].message.content
print(answer)