import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)


def generate_executive_analysis(summary):
    anomalies = summary.get("anomalies", [])
    if anomalies:
        anomaly_details = "\n".join(
            f"- {item['machine']}: {item['energy']:.2f} kWh "
            f"(plant average: {item['average_energy']:.2f} kWh)"
            for item in anomalies
        )
    else:
        anomaly_details = "None detected by the data-driven 25% threshold."

    prompt = f"""
You are CarbonLens AI, an advanced Industrial Sustainability Intelligence system.

Your task is to evaluate the sustainability performance of a manufacturing plant using the provided operational data.

=========================
PLANT INFORMATION
=========================

Plant Name:
{summary['plant']}

=========================
PERFORMANCE METRICS
=========================

• Total Energy Consumption:
{summary['total_energy']:.2f} kWh

• Total Carbon Emissions:
{summary['total_carbon']:.2f} kg CO₂

• Total Electricity Cost:
₹{summary['total_cost']:.2f}

• Highest Energy Consumer:
{summary['highest_machine']}

• Highest Energy Consumption:
{summary['highest_energy']:.2f} kWh

• Predicted Average Energy:
{summary['predicted_energy']:.2f} kWh

• Predicted Average Carbon:
{summary['predicted_carbon']:.2f} kg CO₂

• Data-Driven Energy Warnings:
{anomaly_details}

=========================
INSTRUCTIONS
=========================

Generate a professional executive report.

Use EXACTLY these headings.

## 📋 Executive Summary

Provide a brief assessment of the plant's current sustainability performance.

## ⚠ Key Risks

List exactly 3 concise bullet points.

## 💡 AI Recommendations

List exactly 3 practical recommendations.

## 🌱 Sustainability Outlook

Provide a short concluding paragraph describing the future outlook.

=========================
RULES
=========================

• Do NOT invent numerical values.
• Base every statement only on the supplied statistics.
• Keep the report under 200 words.
• Use clear business language suitable for plant managers and executives.
• Do not mention that you are an AI model.
"""

    try:
        client = _get_groq_client()
        if client is None:
            return "AI analysis is temporarily unavailable. Please try again."

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_completion_tokens=500,
        )
        return response.choices[0].message.content
    except Exception:
        return "AI analysis is temporarily unavailable. Please try again."

