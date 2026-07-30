import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL")
client = OpenAI()
if not model_value:
    raise RuntimeError("OPENAI_MODEL WAS was not found. Add it to the .env file.")

client = OpenAI()

prompt_config = {
    "role": "a patient AI instructor",
    "audience": "a complete beginner",
    "tone": " clear, factual and encouraging",
    "example_type": "restaurant",
    "maximum_bullets": "5",
    "include_summary": True
}

def build_prompt(topic:str, config:dict) -> str:
    """Build a prompt"""
    include_summary = config.get("include_summary", False)
    summary_role = "End with a one-line summary." if include_summary else ""

    return (
        f"Role: You are a {config['role']}\n"
        f"Task: Explain {topic}.\n"
        f"Audience: {config['audience']}\n"
        f"Tone: {config['tone']}\n"
        f"Example: Use a {config['example_type']}\n"
        f"Output: Use at most {config['maximum_bullets']} bullet points.\n"
    )

def ask_llm(prompt: str) -> str:
    response = client.responses.create(model=model_value, input=prompt)
    return response.output_text

topic = input("Enter a topic: ").strip()
if not topic:
    raise ValueError("A topic is required.")

prompt = build_prompt(topic, prompt_config)
print("\nPROMPT:\n", prompt)
#print("\nANSWER:\n", ask_llm(prompt))

"""def ask_llm(prompt: str) -> str:
    SEnd one prompt to the configured model and return the text answer.
    response = client.responses.create(
        model=model_value,
        input=prompt
    )
    return response.output_text

answer = ask_llm(
    "What is an LLM? Explain it to a complete beginner using a restaurant example."
)"""