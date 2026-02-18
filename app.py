import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("malicious_url_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.set_page_config(page_title="Malicious URL Detector", page_icon="🔐")

st.title("🔐 Malicious URL Detection App")
st.write("Enter a URL to check whether it is Safe or Malicious")

# User input
user_input = st.text_input("Enter URL here")

if st.button("Check URL"):

    if user_input.strip() == "":
        st.warning("Please enter a URL")
    else:
        # Transform input
        input_vector = vectorizer.transform([user_input])
        
        # Predict
        prediction = model.predict(input_vector)

        if prediction[0] == 1:
            st.error("🚨 This URL is Malicious!")
        else:
            st.success("✅ This URL is Safe!")
