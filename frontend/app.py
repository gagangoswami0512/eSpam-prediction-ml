import streamlit as st
import requests

API_URL = "http://backend:8000/predict"

st.set_page_config(page_title="Spam Classifier")

st.title("EmAiL SpAm ClAsSiFieR")
email = st.text_area("Enter email:", height=120)

if st.button("Check"):
    if email.strip() == "":
        st.warning("Please enter an email message")
    else:
        try:
            with st.spinner("Analyzing..."):
                r = requests.post(API_URL, json={"message": email})

            if r.status_code == 200:
                data = r.json()

                if data["spam"]:
                    st.error("!!Spam Detected!!")
                else:
                    st.success("||Not Spam||")

                confidence = data.get("confidence", 0)
                st.write(f"Confidence: **{confidence:.2f}%**")

                st.progress(int(confidence))

                keywords = data.get("keywords", [])

                if keywords:
                    highlighted = email
                    for word in keywords:
                        highlighted = highlighted.replace(
                            word, f"**:red[{word}]**"
                        )

                    st.markdown("###Spam Keywords Highlighted")
                    st.markdown(highlighted)

                else:
                    st.info("No strong spam keywords found")

            else:
                st.error("Server error")

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Start FastAPI first.")