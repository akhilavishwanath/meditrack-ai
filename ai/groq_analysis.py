import os

from groq import Groq
from dotenv import load_dotenv

from ai.prompts import SHORTAGE_ANALYSIS_PROMPT

load_dotenv()


def analyze_shortages(report_data):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key is not configured. Add GROQ_API_KEY to enable AI analysis."

    prompt = SHORTAGE_ANALYSIS_PROMPT.format(data=report_data)
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=300,
    )

    return response.choices[0].message.content
