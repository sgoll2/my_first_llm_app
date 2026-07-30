import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key_value = os.getenv("OPENAI_API_KEY")
model_value = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
if not api_key_value:
    print("OPEN_API_KEY is missing. Open .env and add your key.")
else:
    client = OpenAI(api_key=api_key_value)
    response = client.responses.create(model = model_value, input = "Explain an API using one simple restaurant example")

print("\n AI Response \n")
print(response.output_text)
