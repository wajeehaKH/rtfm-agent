from ollama import Client


client = Client(
    host="http://ollama:11434"
)


def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant.

Answer the question using only the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response["message"]["content"]
