
import streamlit as st


def show_profit_calculator():

    st.title("💰 Farming Cost & Profit Calculator")

    st.write("अपनी खेती का खर्च और अनुमानित मुनाफा जानें।")

    st.subheader("🌱 खेती का विवरण")

    crop = st.text_input("फसल का नाम")

    area = st.number_input(
        "खेती का क्षेत्रफल (एकड़)",
        min_value=0.1,
        value=1.0
    )

    st.subheader("📊 खेती का कुल खर्च")

    seed = st.number_input("बीज का खर्च (₹)", min_value=0)
    fertilizer = st.number_input("खाद और उर्वरक (₹)", min_value=0)
    irrigation = st.number_input("सिंचाई का खर्च (₹)", min_value=0)
    labour = st.number_input("मजदूरी (₹)", min_value=0)
    other = st.number_input("अन्य खर्च (₹)", min_value=0)

    st.subheader("🌾 फसल की बिक्री")

    production = st.number_input(
        "कुल उत्पादन (किलोग्राम)",
        min_value=0
    )

    selling_price = st.number_input(
        "प्रति किलो बिक्री मूल्य (₹)",
        min_value=0.0
    )

    if st.button("मुनाफा Calculate करें"):

        total_cost = seed + fertilizer + irrigation + labour + other

        total_income = production * selling_price

        profit = total_income - total_cost

        st.divider()

        st.subheader("📈 खेती का परिणाम")

        st.write(f"**फसल:** {crop if crop else 'जानकारी नहीं दी'}")
        st.write(f"**क्षेत्रफल:** {area} एकड़")

        st.metric("कुल खेती का खर्च", f"₹{total_cost:,.2f}")

        st.metric("कुल बिक्री", f"₹{total_income:,.2f}")

        st.metric("कुल मुनाफा / नुकसान", f"₹{profit:,.2f}")

        if profit > 0:
            st.success("बधाई हो! अनुमानित मुनाफा हुआ है।")
        elif profit < 0:
            st.error("इस हिसाब से खेती में अनुमानित नुकसान हुआ है।")
        else:
            st.info("न खर्च से अधिक मुनाफा हुआ, न नुकसान।")
