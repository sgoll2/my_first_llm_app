import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
model_value = os.getenv("OPENAI_MODEL")
if not model_value:
    raise RuntimeError("OPENAI_MODEL is missing")
client = OpenAI()

examples = [
    {
        "topic": "API",
        "answer": (
            "1"
            "2"
        )
    },
    {
         "topic": "database",
                "answer": (
                    "3"
                    "4"
                )
    }
]

def format_examples(examples: list[dict[str, str]]) -> str:
    """Convert example dic"""
    blocks = []
    for index, example in enumerate(examples, start=1):
        block = (
            f"Example {index}\n"
            f"Topic {example['topic']}\n"
            f"Answer {example['answer']}\n"
        )
        blocks.append(block)
    return "\n\n".join(blocks)

topic = input("Enter a topic:").strip()
print(topic)