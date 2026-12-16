
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API kaha hai bhai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"

prompt1 = "hi"
prompt2 = "explain time travel in detail"
prompt3 = "Write a 1000 word essay on machine learning"

prompts = [prompt1, prompt2, prompt3]

messages = []

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }

    messages.append(message)

response = client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=50
)

usage = response.usage

print(f"Your input tokens: {usage.prompt_tokens}")
print(f"Your output tokens: {usage.completion_tokens}")
print(f"Total tokens: {usage.total_tokens}")
print(f" Finish Response:{response.choices[0].finish_reason}")

print("\nAI Response:")
print(response.choices[0].message.content)