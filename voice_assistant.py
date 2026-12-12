
import speech_recognition as sr
from gtts import gTTS
from io import BytesIO


def listen_hindi(audio_file):
    recognizer = sr.Recognizer()

    try:
        audio_data = sr.AudioFile(
            BytesIO(audio_file.getvalue())
        )

        with audio_data as source:
            audio = recognizer.record(source)

        question = recognizer.recognize_google(
            audio, language="hi-IN"
        )

        return question

    except sr.UnknownValueError:
        return "आवाज समझ नहीं आई। कृपया दोबारा बोलें।"

    except sr.RequestError:
        return "इंटरनेट कनेक्शन की समस्या है।"

    except Exception as error:
        return f"Audio Error: {error}"


def speak_hindi(answer):
    try:
        audio = BytesIO()
        tts = gTTS(text=answer, lang="hi")
        tts.write_to_fp(audio)
        audio.seek(0)
        return audio.getvalue()

    except Exception as error:
        print("Voice Error:", error)
        return None


def get_voice_response(question):
    question = question.lower()

    if "नमस्ते" in question or "नमस्कार" in question:
        return "नमस्ते किसान भाई! BhoomiTech में आपका स्वागत है।"

    elif "मौसम" in question:
        return "मौसम की जानकारी के लिए Weather Intelligence पेज खोलिए।"

    elif "बीमारी" in question or "रोग" in question:
        return "पौधे की फोटो Disease Detection में अपलोड कीजिए।"

    elif "फसल" in question:
        return "फसल चुनने के लिए Crop Recommendation फीचर का उपयोग कीजिए।"

    elif "धन्यवाद" in question:
        return "आपका स्वागत है किसान भाई!"

    else:
        return "कृपया खेती से जुड़ा सवाल थोड़ा विस्तार से पूछिए।"
