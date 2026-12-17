
import streamlit as st


def show_government_schemes():

    st.title("🏛️ किसान सरकारी योजना केंद्र")

    st.write(
        "किसानों के लिए उपयोगी सरकारी योजनाओं की जानकारी।"
    )

    schemes = [

        {
            "name": "PM-KISAN योजना",
            "description": "पात्र किसान परिवारों को सालाना ₹6,000 की आर्थिक सहायता तीन किस्तों में दी जाती है।",
            "link": "https://pmkisan.gov.in/"
        },

        {
            "name": "प्रधानमंत्री फसल बीमा योजना",
            "description": "प्राकृतिक आपदाओं और निर्धारित फसल नुकसान की स्थितियों में पात्र किसानों को बीमा सुरक्षा मिल सकती है।",
            "link": "https://pmfby.gov.in/"
        },

        {
            "name": "किसान क्रेडिट कार्ड (KCC)",
            "description": "पात्र किसानों को कृषि और संबंधित जरूरतों के लिए बैंक से ऋण सुविधा मिल सकती है।",
            "link": "https://www.myscheme.gov.in/"
        },

        {
            "name": "Soil Health Card Scheme",
            "description": "मिट्टी की जाँच और पोषक तत्वों के आधार पर उर्वरक प्रबंधन की सलाह देने वाली योजना।",
            "link": "https://soilhealth.dac.gov.in/"
        }
    ]

    for scheme in schemes:

        with st.container(border=True):

            st.subheader("🌱 " + scheme["name"])

            st.write(scheme["description"])

            st.link_button(
                "सरकारी वेबसाइट खोलें",
                scheme["link"]
            )

    st.info(
        "योजना की पात्रता, सहायता राशि और नियम बदल सकते हैं। "
        "आवेदन से पहले संबंधित सरकारी वेबसाइट पर नवीनतम जानकारी जाँचें।"
    )
