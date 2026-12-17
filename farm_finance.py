
import streamlit as st
import pandas as pd
import os


FILE = "farm_finance.csv"


def show_farm_finance():

    st.title("📒 Farm Expense & Income History")

    st.subheader("नया रिकॉर्ड जोड़ें")

    record_type = st.selectbox(
        "रिकॉर्ड का प्रकार",
        ["खर्च", "आमदनी"]
    )

    description = st.text_input("विवरण")

    amount = st.number_input(
        "राशि (₹)",
        min_value=1
    )

    if st.button("रिकॉर्ड सेव करें"):

        new_record = pd.DataFrame([{
            "type": record_type,
            "description": description,
            "amount": amount
        }])

        if os.path.exists(FILE):
            old = pd.read_csv(FILE)
            data = pd.concat([old, new_record], ignore_index=True)
        else:
            data = new_record

        data.to_csv(FILE, index=False)

        st.success("रिकॉर्ड सेव हो गया!")

    if os.path.exists(FILE):

        data = pd.read_csv(FILE)

        st.subheader("📊 सभी रिकॉर्ड")

        st.dataframe(data, use_container_width=True)

        income = data.loc[data["type"] == "आमदनी", "amount"].sum()
        expense = data.loc[data["type"] == "खर्च", "amount"].sum()

        st.metric("कुल आमदनी", f"₹{income:,.2f}")
        st.metric("कुल खर्च", f"₹{expense:,.2f}")
        st.metric("शुद्ध अंतर", f"₹{income - expense:,.2f}")
