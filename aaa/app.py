import streamlit as st
from textblob import TextBlob

# Title of the app
st.title("Sentiment Analysis Dashboard")
st.write("Enter any text and find out if the sentiment is Positive, Negative, or Neutral.")

# Input text from user
user_input = st.text_area("Enter your text here:")

if st.button("Analyze"):
    if user_input.strip() != "":
        # Perform sentiment analysis
        blob = TextBlob(user_input)
        sentiment_score = blob.sentiment.polarity

        # Determine sentiment
        if sentiment_score > 0:
            sentiment = "Positive 😀"
        elif sentiment_score < 0:
            sentiment = "Negative 😞"
        else:
            sentiment = "Neutral 😐"

        st.write(f"**Sentiment:** {sentiment}")
        st.write(f"**Polarity Score:** {sentiment_score}")
    else:
        st.warning("Please enter some text to analyze.")
