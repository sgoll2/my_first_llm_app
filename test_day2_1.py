import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
client = OpenAI()
topic = input("Enter a topic to explain: ").strip()
prompt = (
    f"Tas: Explain {topic}.\n"
    "Audience: A complete beginner.\n"
    "Context: Use a restaurant or hotel example.\n"
    "Constraint: Use no more than five sentence.\n"
    "Output: End with a one-line summary."
)

response = client.responses.create(
    model=model_value,
    input=prompt
)
print("\n", response.output_text)