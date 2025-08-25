
import os
import streamlit as st
from dotenv import load_dotenv
from planner import plan_itinerary, detect_llm_backend
from export import export_to_docx

load_dotenv()

st.set_page_config(page_title="AI Travel Agent", page_icon="🧭", layout="wide")

st.title("🧭 AI Travel Agent — מתכנן טיולים חכם")
st.caption("מופעל בענן או מקומית. עובד גם במצב הדגמה ללא מפתחות API.")

with st.sidebar:
    st.header("⚙️ הגדרות")
    mock_mode = os.getenv("MOCK_MODE", "true").lower() == "true"
    mock_mode = st.toggle("Mock Mode (ללא API)", value=mock_mode, help="כאשר פעיל, האפליקציה משתמשת בנתוני דמו.")
    currency = st.selectbox("מטבע", ["USD", "EUR", "ILS", "GBP"], index=["USD","EUR","ILS","GBP"].index(os.getenv("DEFAULT_CURRENCY","USD")))
    st.divider()
    st.markdown("**מצב ה-LLM**: ")
    st.code(detect_llm_backend(), language="text")

st.subheader("הזינו פרטי טיול")
col1, col2, col3 = st.columns(3)
with col1:
    origin = st.text_input("שדה מוצא (עיר/שדה תעופה)", value="Tel Aviv")
with col2:
    destination = st.text_input("יעד", value="Rome")
with col3:
    days = st.number_input("מספר ימים", min_value=1, max_value=30, value=5)

col4, col5 = st.columns(2)
with col4:
    interests = st.multiselect("תחומי עניין", ["אוכל", "אמנות", "היסטוריה", "טבע", "קניות", "חיי לילה", "ילדים"], default=["אוכל","היסטוריה"])
with col5:
    budget = st.select_slider("תקציב יומי (הערכה)", options=["חסכוני","בינוני","פרימיום"], value="בינוני")

notes = st.text_area("העדפות נוספות (אלרגיות, קצב, מגבלות, תאריכים מדויקים)")

if st.button("✨ בנה מסלול"):
    with st.spinner("מחשב מסלול חכם…"):
        result = plan_itinerary(
            origin=origin,
            destination=destination,
            days=int(days),
            interests=interests,
            budget=budget,
            notes=notes,
            currency=currency,
            mock_mode=mock_mode,
        )
    st.success("מסלול מוכן!")

    st.subheader("סיכום טיול")
    st.write(result["summary"]) 

    st.subheader("מסלול יומי")
    for day in result["itinerary"]:
        with st.expander(f"יום {day['day']} — {day['title']}"):
            st.write(day["morning"]) 
            st.write(day["afternoon"]) 
            st.write(day["evening"]) 
            if day.get("tips"):
                st.info(day["tips"]) 

    st.subheader("טיסות מוצעות")
    if result.get("flights"):
        st.table(result.get("flights", []))
    else:
        st.caption("אין תוצאות (בדקו מפתחות API או מצב דמו)")

    st.subheader("מזג אוויר (משוער)")
    if result.get("weather"):
        st.table(result.get("weather", []))
    else:
        st.caption("אין תוצאות (בדקו מפתחות API או מצב דמו)")

    st.subheader("מקומות מומלצים")
    if result.get("places"):
        st.table(result.get("places", []))
    else:
        st.caption("אין תוצאות (בדקו מפתחות API או מצב דמו)")

    if st.download_button("⬇️ הורד כקובץ Word (DOCX)", data=export_to_docx(result), file_name=f"itinerary_{destination}.docx"):
        st.toast("הקובץ נשמר!", icon="✅")
