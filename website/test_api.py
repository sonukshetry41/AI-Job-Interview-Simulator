import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model=os.getenv("OPENAI_MODEL"),
    input="Ask me one basic AI interview question suitable for a business student."
)

print("API CONNECTION SUCCESSFUL")
print(response.output_text)
