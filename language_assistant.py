
import streamlit as st


def show_language_assistant():

    st.title("🌍 Multilingual Farmer Assistant")

    language = st.selectbox(
        "भाषा चुनें",
        ["हिंदी", "English", "বাংলা", "मराठी", "ਪੰਜਾਬੀ"]
    )

    messages = {
        "हिंदी": "नमस्ते किसान भाई! BhoomiTech में आपका स्वागत है।",
        "English": "Welcome to BhoomiTech Farmer Assistant!",
        "বাংলা": "BhoomiTech কৃষক সহায়তায় আপনাকে স্বাগতম!",
        "मराठी": "BhoomiTech शेतकरी सहाय्यामध्ये आपले स्वागत आहे!",
        "ਪੰਜਾਬੀ": "BhoomiTech ਕਿਸਾਨ ਸਹਾਇਤਾ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ!"
    }

    st.success(messages[language])

    st.write(
        "यह संस्करण भाषा के अनुसार स्वागत संदेश दिखाता है। "
        "पूरी वेबसाइट का अनुवाद अभी इसमें शामिल नहीं है।"
    )
