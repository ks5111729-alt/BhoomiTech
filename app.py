
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
from treatment import get_treatment
from weather import get_weather
from crop_recommendation import recommend_crop
from voice_assistant import listen_hindi, speak_hindi, get_voice_response
from farmer_history import save_history, get_history
from farming_expert import get_farming_answer
from marketplace import show_marketplace
from profit_calculator import show_profit_calculator
from government_schemes import show_government_schemes
from crop_calendar import show_crop_calendar
from fertilizer_calculator import show_fertilizer_calculator
from mandi_prices import show_mandi_prices
from farm_finance import show_farm_finance
from language_assistant import show_language_assistant
from pathlib import Path

st.set_page_config(
    page_title="BhoomiTech | Smart Agriculture",
    page_icon="🌿",
    layout="wide"
)
# Load BhoomiTech Custom CSS

css_file = Path(__file__).parent / "style.css"

with open(css_file, "r", encoding="utf-8") as file:
    css = file.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)
# Load AI model
@st.cache_resource
def load_ai():
    model = tf.keras.models.load_model(
        "models/bhoomitech_model.keras"
    )
    with open("models/class_names.txt", "r") as f:
        classes = f.read().splitlines()
    return model, classes


# Premium UI Design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #F3F6EF;
    font-family: 'Inter', sans-serif;
    color: #183D2D;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #103D2D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #153F2E !important;
    font-weight: 800 !important;
}

p, label, span {
    color: #304C3D;
}

.hero {
    background: linear-gradient(120deg, #0A3829, #14734C);
    padding: 42px 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 38px;
}

.hero p {
    color: #D6F1E2 !important;
    font-size: 16px;
}

.feature-card {
    background: white;
    border: 1px solid #DFEADF;
    border-radius: 18px;
    padding: 23px;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(20,60,40,0.05);
}

.feature-card h3 {
    font-size: 19px;
    margin-bottom: 8px;
}

.feature-card p {
    color: #536B5B !important;
    font-size: 14px;
}

.section-card {
    background: white;
    border: 1px solid #DFEADF;
    border-radius: 20px;
    padding: 25px;
}

.stButton > button {
    background: #14734C;
    color: white !important;
    border: none;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #0B5035;
    border: none;
}

[data-testid="stFileUploader"] {
    background: #F7FAF5;
    border: 2px dashed #91BCA1;
    border-radius: 15px;
    padding: 15px;
}

[data-testid="stFileUploader"] * {
    color: #244B35 !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.markdown("# 🌿 BhoomiTech")
st.sidebar.caption("SMART AGRICULTURE PLATFORM")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
["Home", "Disease Detection", "Weather Intelligence", "Crop Recommendation", "Hindi Voice Assistant","AI Farming Expert","Direct Marketplace","Farming Profit Calculator","Government Schemes","Crop Calendar",
"Fertilizer Calculator",
"Mandi Prices",
"Farm Finance",
"Multilingual Assistant","Farmer History", "About"]
)

st.sidebar.markdown("---")
st.sidebar.success("AI Model Connected")


# HOME PAGE

if page == "Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">🌿 SMART AGRICULTURE PLATFORM</div>
        <h1>Welcome to BhoomiTech</h1>
        <h2>Smart Farming. Better Future.</h2>
        <p>
            Empowering farmers with Artificial Intelligence,
            smart technology and agricultural information.
        </p>
        <div class="hero-highlight">
            🌱 Technology for Farmers | Innovation for Agriculture
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("## 🌾 Your Smart Farming Dashboard")
    st.caption("Explore intelligent tools for better farming decisions.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🔬</div>
            <h3>AI Disease Detection</h3>
            <p>Analyze supported plant leaf images and
            identify possible crop diseases.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🌦️</div>
            <h3>Weather Intelligence</h3>
            <p>Check weather information to support
            smarter farming decisions.</p>
        </div>
        """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🌱</div>
            <h3>AI Farming Expert</h3>
            <p>Get agriculture guidance and answers
            to common farming questions.</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🛒</div>
            <h3>Direct Marketplace</h3>
            <p>Connect farmers and buyers for
            direct agricultural selling.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("## 🚀 More Smart Agriculture Tools")

    col5, col6, col7 = st.columns(3)

    with col5:
        st.markdown("""
        <div class="small-feature-card">
            <h3>💰 Profit Calculator</h3>
            <p>Estimate farming income and expenses.</p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="small-feature-card">
            <h3>📅 Crop Calendar</h3>
            <p>Explore crop seasons and growth stages.</p>
        </div>
        """, unsafe_allow_html=True)

    with col7:
        st.markdown("""
        <div class="small-feature-card">
            <h3>🏛️ Government Schemes</h3>
            <p>Explore useful farmer welfare schemes.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.info(
        "💡 Select any feature from the sidebar to explore "
        "BhoomiTech's agriculture tools."
    )

    st.markdown("""
    <div class="footer-box">
        <h3>🌿 BhoomiTech</h3>
        <p>Smart Agriculture • Artificial Intelligence • Better Future</p>
    </div>
    """, unsafe_allow_html=True)


# DISEASE DETECTION



# DISEASE DETECTION
elif page == "Disease Detection":

    st.markdown("""
    <div class="hero">
        <h1>AI Plant Health Scanner 🔬</h1>
        <p>Discover possible plant diseases through intelligent image analysis.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Upload Your Plant Image")

    uploaded_file = st.file_uploader(
        "Choose a clear leaf image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.image(
                image,
                caption="Uploaded Plant Leaf",
                use_container_width=True
            )

        with col2:
            st.markdown("""
            <div class="section-card">
                <h3>🌿 Image Ready</h3>
                <p>Your image has been uploaded successfully.</p>
                <p>Click below to start AI analysis.</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🔍 Detect Plant Disease"):

                with st.spinner("BhoomiTech AI is analysing your image..."):

                    try:
                        model, classes = load_ai()

                        resized = image.resize((128, 128))
                        array = np.array(
                            resized,
                            dtype=np.float32
                        )
                        array = np.expand_dims(array, axis=0)

                        predictions = model.predict(
                            array,
                            verbose=0
                        )

                        index = int(np.argmax(predictions[0]))
                        confidence = float(predictions[0][index])

                        result = classes[index]
                        save_history(
                       "Disease Detection",
                        f"Detected: {result} | Confidence: {confidence * 100:.2f}%"
                       )

                        
# Hindi Treatment Guide
                        guide = get_treatment(result)

                        st.markdown("## 🌿 किसान सहायता केंद्र")

                        st.subheader("🔬 बीमारी की जानकारी")
                        st.write(guide["name"])

                        st.subheader("🩺 संभावित लक्षण")
                        st.write(guide["symptoms"])

                        st.subheader("🛡️ बचाव के उपाय")
                        for tip in guide["prevention"]:
                         st.markdown(f"- {tip}")

                        st.subheader("🌱 आगे क्या करें?")
                        st.info(guide["care"])

                        st.caption(
                         "ध्यान दें: यह शुरुआती मार्गदर्शन है। "
                        "बीमारी की पुष्टि कृषि विशेषज्ञ से करवाएँ।"
                        )



                        st.markdown("## AI Analysis Result")

                        st.markdown(
                            f"""
                            <div class="section-card">
                                <h3>🌱 {result.replace("___", " - ").replace("_", " ")}</h3>
                                <p>AI prediction confidence</p>
                                <h2>{confidence * 100:.2f}%</h2>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        if confidence >= 0.70:
                            st.success("AI found a likely match.")
                        else:
                            st.warning(
                                "Low confidence. Please upload another "
                                "clear image and seek expert confirmation."
                            )

                        st.info(
                            "Educational AI prediction only. This is not "
                            "a confirmed diagnosis. Do not apply pesticides "
                            "based only on this result."
                        )

                    except Exception as e:
                        st.error(f"Prediction Error: {e}")

    else:
        st.markdown("""
        <div class="section-card">
            <h3>📸 Waiting for Leaf Image</h3>
            <p>Upload a JPG or PNG image to begin plant health analysis.</p>
        </div>
        """, unsafe_allow_html=True)


elif page == "Weather Intelligence":

    st.markdown("""
    <div class="hero">
        <h1>🌦️ Weather Intelligence</h1>
        <p>Real-time weather information for smarter farming.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📍 Select Your City")

    city = st.text_input(
        "Enter city name",
        placeholder="Example: Lucknow"
    )

    if st.button("🌤️ Get Weather Report"):

        if city.strip():

            with st.spinner("Fetching live weather data..."):

                weather = get_weather(city.strip())

            if "error" in weather:
                st.error(weather["error"])

            else:
                st.success(
                    f"Weather Report: {weather['city']}, "
                    f"{weather['country']}"
                )

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Temperature",
                    f"{weather['temperature']} °C"
                )

                col2.metric(
                    "Humidity",
                    f"{weather['humidity']}%"
                )

                col3.metric(
                    "Wind Speed",
                    f"{weather['wind']} km/h"
                )

                col4.metric(
                    "Rain Probability",
                    f"{weather['rain_probability']}%"
                )

                st.markdown("### 🌱 Farming Weather Details")

                col5, col6 = st.columns(2)

                col5.metric(
                    "Feels Like",
                    f"{weather['feels_like']} °C"
                )

                col6.metric(
                    "Today's Rain",
                    f"{weather['rain']} mm"
                )

                st.markdown("### 🌡️ Today's Temperature Range")

                st.write(
                    f"Minimum: {weather['min_temp']} °C"
                )

                st.write(
                    f"Maximum: {weather['max_temp']} °C"
                )

                st.info(
                    "मौसम की जानकारी को फसल की स्थिति के साथ समझें। "
                    "बारिश की संभावना और स्थानीय खेत की परिस्थितियों "
                    "को देखकर ही सिंचाई या छिड़काव का निर्णय लें।"
                )

        else:
            st.warning("Please enter a city name.")

# CROP RECOMMENDATION PAGE
elif page == "Crop Recommendation":

    st.markdown("""
    <div class="hero">
        <h1>🌾 AI Crop Recommendation</h1>
        <p>Smart crop suggestions based on soil and weather conditions.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🌱 Enter Soil and Weather Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            max_value=200.0,
            value=50.0
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            max_value=200.0,
            value=40.0
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            max_value=200.0,
            value=40.0
        )

    with col2:
        temperature = st.number_input(
            "Temperature (°C)",
            min_value=-10.0,
            max_value=60.0,
            value=25.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

    with col3:
        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=3000.0,
            value=100.0
        )

    st.write("")

    if st.button("🌾 Recommend Best Crop"):

        with st.spinner("Analysing soil and weather conditions..."):

            result = recommend_crop(
                nitrogen,
                phosphorus,
                potassium,
                temperature,
                humidity,
                ph,
                rainfall
            )
            save_history(
             "Crop Recommendation",
               f"Recommended Crop: {result['crop']} | {result['reason']}"
              )

        st.markdown("## 🌿 AI Recommendation Result")

        st.markdown(
            f"""
            <div class="section-card">
                <h2>🌾 {result['crop']}</h2>
                <p>{result['reason']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.info(
            "यह शुरुआती नियम-आधारित सुझाव है। "
            "फसल चुनने से पहले स्थानीय मिट्टी की जाँच, "
            "जल उपलब्धता और कृषि विशेषज्ञ की सलाह जरूर लें।"
        )

# FARMER HISTORY PAGE
elif page == "Farmer History":

    st.markdown("""
    <div class="hero">
        <h1>📋 Farmer History</h1>
        <p>Your personal digital farming diary.</p>
    </div>
    """, unsafe_allow_html=True)

    records = get_history()

    if records:

        st.success(f"Total Activities: {len(records)}")

        for record in records:

            with st.expander(
                f"🌱 {record['Activity']} | {record['Date']} {record['Time']}"
            ):

                st.write("**Activity:**", record["Activity"])
                st.write("**Details:**", record["Details"])

    else:
        st.info(
            "अभी कोई रिकॉर्ड सेव नहीं है। "
            "Disease Detection या Crop Recommendation का उपयोग करने पर "
            "यहाँ रिकॉर्ड दिखाई देंगे।"
        )

elif page == "Hindi Voice Assistant":

    st.title("🎙️ BhoomiTech Hindi Voice Assistant")
    st.write("नमस्ते किसान भाई! खेती से जुड़ा सवाल हिंदी में पूछिए।")

    audio_file = st.audio_input("अपना सवाल रिकॉर्ड करें")

    if audio_file is not None:

        if st.button("सवाल पूछें"):

            with st.spinner("आपकी आवाज समझी जा रही है..."):

                question = listen_hindi(audio_file)

                st.subheader("आपका सवाल:")
                st.write(question)

                answer = get_voice_response(question)

                st.subheader("BhoomiTech का जवाब:")
                st.success(answer)

                audio_response = speak_hindi(answer)

                if audio_response:
                    st.audio(audio_response, format="audio/mp3")
# ABOUT PAGE
elif page == "About":

    st.markdown("""
    <div class="hero">
        <h1>About BhoomiTech 🌿</h1>
        <p>Technology for a smarter and healthier agricultural future.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h3>Our Vision</h3>
        <p>
        BhoomiTech is an AI-powered agriculture project designed
        to help farmers identify possible plant diseases using
        leaf images.
        </p>
        <h3>Our Technology</h3>
        <p>Python • Streamlit • TensorFlow • Artificial Intelligence</p>
        <h3>Our Mission</h3>
        <p>Making agricultural technology more accessible and useful.</p>
    </div>
    """, unsafe_allow_html=True)





elif page == "AI Farming Expert":
    st.title("🌱 BhoomiTech AI Farming Expert")

    st.write(
        "खेती से जुड़े सवाल पूछें और हिंदी में सलाह प्राप्त करें।"
    )

    crop = st.text_input("फसल का नाम")

    location = st.text_input("आपका जिला या शहर")

    stage = st.selectbox(
        "फसल की अवस्था",
        [
            "बुवाई",
            "बढ़ने की अवस्था",
            "फूल आने की अवस्था",
            "फल आने की अवस्था",
            "कटाई"
        ]
    )

    question = st.text_area(
        "अपना खेती से जुड़ा सवाल लिखें"
    )

    if st.button("AI से जवाब प्राप्त करें"):

        if not question.strip():
            st.warning("कृपया अपना सवाल लिखें।")

        else:
            with st.spinner("जवाब तैयार हो रहा है..."):

                answer = get_farming_answer(
                    question,
                    crop,
                    location,
                    stage
                )

            st.markdown("### 🌿 BhoomiTech का जवाब")
            st.markdown(answer)



elif page == "Direct Marketplace":
    show_marketplace()

elif page == "Farming Profit Calculator":
    show_profit_calculator()

elif page == "Government Schemes":
    show_government_schemes()  
elif page == "Crop Calendar":
    show_crop_calendar()

elif page == "Fertilizer Calculator":
    show_fertilizer_calculator()

elif page == "Mandi Prices":
    show_mandi_prices()

elif page == "Farm Finance":
    show_farm_finance()

elif page == "Multilingual Assistant":
    show_language_assistant()      
st.markdown("""
<div style="text-align:center; padding:30px; color:#63796A;">
    🌿 BhoomiTech AI | Smart Agriculture for Tomorrow
</div>
""", unsafe_allow_html=True)