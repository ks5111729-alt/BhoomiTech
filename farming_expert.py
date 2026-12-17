import os
import requests
import streamlit as st
from agri_knowledge import get_agriculture_answer


def get_api_key():
    try:
        return st.secrets["OPENAI_API_KEY"]
    except Exception:
        return os.getenv("OPENAI_API_KEY")


def get_farming_answer(question, crop="", location="", stage=""):

    api_key = get_api_key()

    if not question.strip():
        return "कृपया खेती से जुड़ा अपना सवाल लिखें।" 
    if not api_key:
        return get_agriculture_answer(question)

    prompt = f"""
    You are BhoomiTech Farming Expert.

    Help farmers with agriculture-related questions.

    Farmer Information:
    Crop: {crop}
    Location: {location}
    Crop Stage: {stage}

    Farmer Question:
    {question}

    Instructions:
    1. Answer in simple Hindi.
    2. Give practical and understandable advice.
    3. Ask for missing information when necessary.
    4. Never invent pesticide dosage.
    5. Consider local climate and crop conditions.
    6. Mention uncertainty when diagnosis is unclear.
    7. Recommend consulting an agriculture expert
       for serious or uncertain crop problems.
    8. Never guarantee crop yield or profit.

    Give the answer in this format:
    समस्या:
    संभावित कारण:
    समाधान:
    सावधानियां:
    """

    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a responsible agriculture assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.4
            },
            timeout=60
        )

        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"]

    except Exception as error:
        return f"AI से जवाब प्राप्त नहीं हुआ। कृपया दोबारा प्रयास करें। विवरण: {error}"