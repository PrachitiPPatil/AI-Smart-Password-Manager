from openai import OpenAI
from config import OPENROUTER_API_KEY, BASE_URL, MODEL

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=BASE_URL
)


def ask_ai(prompt):

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert cybersecurity assistant. "
                        "Give short, practical, and easy-to-understand advice."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=300
        )

        return response.choices[0].message.content.strip()

    except Exception as e:

        return f"AI Error: {e}"