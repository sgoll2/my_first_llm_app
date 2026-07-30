import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
client = OpenAI()


def ask_llm(prompt: str) -> str:
    response = client.responses.create(
            model=model_value,
            input=prompt
        )
    return response.output_text

prompt_parts = {
    "role": "a patient AI instructor",
    "task": "explain what an LLM is",
    "audience": "a complete beginner",
    "context": " use a restaurant example",
    "constraint": "use no more than five sentences",
    "output": "end with one-line summary"
}

prompt = (
    f"Role: {prompt_parts['role']}\n"
    f"Task: {prompt_parts['task']}\n"
    f"Audience: {prompt_parts['audience']}\n"
    f"Context: {prompt_parts['context']}\n"
    f"Constraint: {prompt_parts['constraint']}\n"
    f"Output: {prompt_parts['output']}")

print("Prompt:\n", prompt)
print("Dictionary :\n", prompt_parts)