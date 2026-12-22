
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

# STEP 1: Knowledge Base
knowledge_base = {
    "age": "The age of Aayushman Singh is 22 years old.",
    "networth": "Aayushman's net worth is currently unknown."
}

# STEP 2: Retrieval
def retrieve_info(question):

    question = question.lower()

    if "age" in question:
        return knowledge_base["age"]

    elif "networth" in question or "net worth" in question:
        return knowledge_base["networth"]

    return None


# STEP 3: Generate Answer
def ask_llm(question):

    context = retrieve_info(question)

    if context is None:
        return "I don't have relevant information in my knowledge base."

    sys_prompt = f"""
    Answer in one line only.
    Answer strictly using the following context.
    Do not hallucinate or introduce external information.

    Context: {context}
    """

    messages = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": question}
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    return response.choices[0].message.content


# STEP 4: Test
print(ask_llm("how rish is Aayushman"))
