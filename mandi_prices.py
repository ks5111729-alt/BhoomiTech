
import streamlit as st
import requests


def show_mandi_prices():

    st.title("🏪 Mandi Price Information")

    st.write("सरकारी Agmarknet पोर्टल से मंडी भाव देखें।")

    st.link_button(
        "Agmarknet सरकारी पोर्टल खोलें",
        "https://agmarknet.gov.in/"
    )

    st.link_button(
        "e-NAM पोर्टल खोलें",
        "https://www.enam.gov.in/"
    )

    st.info(
        "यह संस्करण सरकारी पोर्टल का लिंक देता है। "
        "यह अभी लाइव मंडी भाव अपने आप डाउनलोड नहीं करता।"
    )
