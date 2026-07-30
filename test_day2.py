import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
client = OpenAI()
user_instructions = (
    "You are a patient instructor teaching complete beginners."
    "Explain clearly and briefly."
    "Use one practical real-world example."
    "Avoid unnessary techincal jargon."
)
#print(type(user_instructions))

question = input("Ask the AI: ").strip();
response = client.responses.create(
    model=model_value,
    instructions=user_instructions,
    input=question
)
print(response.output_text)