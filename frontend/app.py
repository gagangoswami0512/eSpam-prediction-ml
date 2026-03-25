import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("📧 Email Spam Classifier!")

email = st.text_area("Enter email")

if st.button("Check"):
    if email.strip() == "":
        st.warning("Please enter an email message")
    else:
        try:
            r = requests.post(API_URL, json={"message": email})

            if r.status_code == 200:
                st.success("🚨 Spam" if r.json()["spam"] else "✅ Not Spam")
            else:
                st.error("Server error")

        except requests.exceptions.ConnectionError:
            st.error("❌ Backend is not running. Start FastAPI first.")
