from pathlib import Path
import os

from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is not configured.")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


def generate_executive_analysis(summary):
    prompt = f"""
You are a Senior Industrial Sustainability Consultant.

Analyze this manufacturing plant data.

Plant: {summary['plant']}

Total Energy Consumption:
{summary['total_energy']:.2f} kWh

Total Carbon Emissions:
{summary['total_carbon']:.2f} kg CO₂

Total Electricity Cost:
₹{summary['total_cost']:.2f}

Highest Energy Consumer:
{summary['highest_machine']}

Highest Energy Consumption:
{summary['highest_energy']:.2f} kWh

Predicted Average Energy:
{summary['predicted_energy']:.2f} kWh

Predicted Average Carbon:
{summary['predicted_carbon']:.2f} kg CO₂

Generate EXACTLY these sections:

## 📋 Executive Summary

## ⚠ Key Risks

- Provide concise data-grounded risks.

## 💡 Recommendations

- Provide practical recommendations.

## 🌱 Sustainability Outlook

Provide a concise concluding assessment.

Rules:
- Use ONLY the supplied statistics.
- Do not invent numerical values.
- Do not invent machines.
- Do not claim measurements that were not supplied.
- Keep the response under 250 words.
- Be professional and concise.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=0.3,
        max_completion_tokens=500,
        include_reasoning=False,
    )

    return response.choices[0].message.content
