import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL")
client = OpenAI()
if not model_value:
    raise RuntimeError("OPENAI_MODEL WAS was not found. Add it to the .env file.")

client = OpenAI()

def ask_llm(prompt: str) -> str:
    response = client.responses.create(model=model_value, input=prompt)
    return response.output_text

prompts =[
    "Explain vector database.",
    (
        "Explain vector database to a complete beginner."
        "Use a library analogy and no more than five sentences."
    ),
    (
        "Role: a patient AI instructor\n"
        "Task: explain what an LLM is\n"
        "Audience: a complete beginner\n"
        "Context: use a restaurant example\n"
        "Constraint: use no more than five sentences\n"
        "Output: end with one-line summary\n"
    ),
]

results: list[dict[str, str]] = []

for number, prompt in enumerate(prompts, start=1):
    print(f"\n{'=' * 60}\nPROMPT {number}\n{'=' * 60}")
    print(prompt)
    #answer = ask_llm(prompt)
    answer = number
    results.append({"PromptDef": prompt, "PromptRes": answer})

    print("\nANSWER\n")
    print(answer)

print("Results:\n", results)

#print("Individual prompt:\n", prompts[2])