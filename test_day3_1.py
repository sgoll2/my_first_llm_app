import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
client = OpenAI()
user_instructions = (
    "You are a patient AI nstructor."
    "Follow the requested audience, analogy, limits, and output fomrat"
)

def ask_llm(prompt: str) -> str:
    response = client.responses.create(
        model=model_value,
        instructions=user_instructions,
        input=prompt
    )
    return response.output_text

def build_prompt(
        topic: str,
        audience: str,
        analogy: str,
        sentence_limit: int
) -> str:
    prompt = (
        f"Task: Explain {topic}.\n"
        f"Audience: {audience}.\n"
        f"Analogy: Use a {analogy} example.\n"
        f"Constraint: Use no more than {sentence_limit} sentences.\n"
        "Output: End with a one-line summary."
    )
    return prompt

ask_user = input("Enter your question:").strip()

prompt = build_prompt(
    topic=ask_user,
    audience="a complete beginner",
    analogy="restaurant",
    sentence_limit=5
)

print("PROMPT SENT TO THE MODEL:\n")
print(prompt)

#prompt = "What is an LLM? Explain using a restaurant example."
answer = ask_llm(prompt)
print("\nASSISTANT\n")
print(answer)