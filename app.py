from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")

client = OpenAI(api_key=api_key)

system_content = "Act like you are a senior Python developer. Explain clearly."
question = input("Ask a question: ")

response = client.responses.create(
    model="gpt-4o-mini",
    input=[
        {"role":"system", "content":system_content},
        {"role": "user", "content": question}
    ],
    temperature=0.2
)

print("\nAnswer: \n" + response.output_text)






# RAG Implementation Pending
with open(" ", "r", encoding="utf-8") as contents:
    document_text = contents.read()