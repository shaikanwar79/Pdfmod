import openai
import os

openai.api_key = os.environ.get("OPENAI_API_KEY")

def summarize_text(text):
    if not openai.api_key:
        return None

    text = text[:8000]  # safety limit

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": f"Summarize:\n{text}"}]
    )

    return response.choices[0].message.content