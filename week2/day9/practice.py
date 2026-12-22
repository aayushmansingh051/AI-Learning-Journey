import os
from time import sleep
import groq from Groq
from dotenv import load_dotenv
load_dotenv()
my_api_key=os.getenv("groq_api_key")

if not my_api_key:
    raise ValueError("this was not the correct groq api")

client=groq(my_api_key)
model="openai/gpt-oss-120b"
response=client.chat.completion