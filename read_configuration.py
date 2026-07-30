import os
from dotenv import load_dotenv
load_dotenv()
model = os.getenv("OPENAI_MODEL")
print("Configured model:", model)
api_key = os.getenv("OPENAI_API_KEY")
print("OpenAPI key :", bool{api_key})