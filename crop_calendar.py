
import streamlit as st


def show_crop_calendar():

    st.title("📅 Crop Calendar & Farming Planner")

    calendars = {
        "गेहूँ": {
            "season": "रबी",
            "sowing": "अक्टूबर से दिसंबर",
            "harvest": "मार्च से अप्रैल",
            "stages": "बुवाई → अंकुरण → बढ़वार → बालियाँ → कटाई"
        },
        "धान": {
            "season": "खरीफ",
            "sowing": "क्षेत्र और किस्म के अनुसार जून से जुलाई",
            "harvest": "सितंबर से नवंबर",
            "stages": "नर्सरी → रोपाई → कल्ले → फूल → कटाई"
        },
        "मक्का": {
            "season": "खरीफ / रबी (क्षेत्र के अनुसार)",
            "sowing": "मौसम और क्षेत्र के अनुसार",
            "harvest": "किस्म और बुवाई के समय के अनुसार",
            "stages": "बुवाई → अंकुरण → बढ़वार → फूल → कटाई"
        },
        "चना": {
            "season": "रबी",
            "sowing": "अक्टूबर से नवंबर",
            "harvest": "फरवरी से मार्च",
            "stages": "बुवाई → शाखाएँ → फूल → फलियाँ → कटाई"
        }
    }

    crop = st.selectbox("अपनी फसल चुनें", list(calendars.keys()))

    data = calendars[crop]

    st.subheader("🌱 फसल की जानकारी")
    st.write("मौसम:", data["season"])
    st.write("बुवाई का सामान्य समय:", data["sowing"])
    st.write("कटाई का सामान्य समय:", data["harvest"])
    st.write("विकास की अवस्थाएँ:", data["stages"])

    st.info("ये सामान्य समय हैं। स्थानीय कृषि विभाग और मौसम के अनुसार बदलाव करें।")
