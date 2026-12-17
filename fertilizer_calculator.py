
import streamlit as st


def show_fertilizer_calculator():

    st.title("🧪 Fertilizer Calculator")

    area = st.number_input(
        "खेत का क्षेत्रफल (एकड़)",
        min_value=0.1,
        value=1.0
    )

    dose = st.number_input(
        "प्रति एकड़ अनुशंसित मात्रा (kg)",
        min_value=0.0
    )

    if st.button("कुल मात्रा निकालें"):

        total = area * dose

        st.success(f"कुल मात्रा: {total:.2f} kg")

    st.warning(
        "यह केवल गणना का साधन है। सही उर्वरक और मात्रा "
        "मिट्टी की जाँच तथा कृषि विशेषज्ञ की सलाह से तय करें।"
    )
