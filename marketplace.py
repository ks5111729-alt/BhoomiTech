
import streamlit as st
from supabase import create_client


@st.cache_resource
def get_supabase():
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)


def show_marketplace():

    st.title("🌾 BhoomiTech Direct Marketplace")
    st.write("किसान और खरीदार सीधे जुड़ें।")

    try:
        supabase = get_supabase()
    except Exception as e:
        st.error("Database connection नहीं हो पाया।")
        st.write(str(e))
        return

    tab1, tab2 = st.tabs([
        "🌱 फसल बेचें",
        "🛒 फसल खरीदें"
    ])

    # -------------------------
    # TAB 1: SELL CROPS
    # -------------------------

    with tab1:

        st.subheader("अपनी फसल की जानकारी दें")

        farmer = st.text_input("किसान का नाम")
        crop = st.text_input("फसल का नाम")

        quantity = st.number_input(
            "मात्रा (किलोग्राम)",
            min_value=1,
            step=1
        )

        price = st.number_input(
            "प्रति किलो कीमत (₹)",
            min_value=1.0
        )

        location = st.text_input("गाँव / जिला")
        contact = st.text_input("मोबाइल नंबर")

        quality = st.selectbox(
            "फसल की गुणवत्ता",
            ["A Grade", "B Grade", "C Grade"]
        )

        if st.button("फसल की Listing जोड़ें"):

            if not all([
                farmer.strip(),
                crop.strip(),
                location.strip(),
                contact.strip()
            ]):
                st.warning("कृपया सभी जानकारी भरें।")

            elif not contact.isdigit() or len(contact) != 10:
                st.warning("10 अंकों का मोबाइल नंबर डालें।")

            else:
                try:
                    supabase.table(
                        "marketplace_listings"
                    ).insert({
                        "farmer": farmer.strip(),
                        "crop": crop.strip(),
                        "quantity": int(quantity),
                        "price": float(price),
                        "location": location.strip(),
                        "contact": contact,
                        "quality": quality
                    }).execute()

                    st.success(
                        "आपकी फसल की Listing सेव हो गई!"
                    )

                except Exception as e:
                    st.error("Listing सेव नहीं हुई।")
                    st.write("असली Error:", str(e))

    # -------------------------
    # TAB 2: BUY CROPS
    # -------------------------

    with tab2:

        st.subheader("उपलब्ध फसलें")

        search = st.text_input("फसल खोजें")

        try:
            result = (
                supabase.table("marketplace_listings")
                .select("*")
                .order("id", desc=True)
                .execute()
            )

            listings = result.data or []

            if search:
                listings = [
                    item for item in listings
                    if search.lower() in item["crop"].lower()
                ]

            if listings:

                for item in listings:

                    with st.container(border=True):

                        st.subheader(
                            f"🌾 {item['crop']}"
                        )

                        st.write(
                            f"**किसान:** {item['farmer']}"
                        )

                        st.write(
                            f"**मात्रा:** {item['quantity']} kg"
                        )

                        st.write(
                            f"**कीमत:** ₹{item['price']} प्रति kg"
                        )

                        st.write(
                            f"**स्थान:** {item['location']}"
                        )

                        st.write(
                            f"**गुणवत्ता:** {item['quality']}"
                        )

                        st.write(
                            f"**संपर्क:** {item['contact']}"
                        )

            else:
                st.info("अभी कोई फसल उपलब्ध नहीं है।")

        except Exception as e:
            st.error("फसलें लोड नहीं हो पाईं।")
            st.write("असली Error:", str(e))
