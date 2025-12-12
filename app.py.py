import streamlit as st
import pickle

# Load the full pipeline (vectorizer + classifier)
model = pickle.load(open("wealthsentiment.pickle", "rb"))

st.title("Sentiment Analysis of Article")

user_input = st.text_input("Enter text:")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter text.")
    else:
        prediction = model.predict([user_input])[0]
        label = "Positive" if prediction == 1 else "Negative"
        st.success(f"Prediction: {label}")
