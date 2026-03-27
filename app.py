import streamlit as st
from keybert import KeyBERT

st.title("🔑 Keyword Extractor")
st.write("Paste any text below and I'll find the top 5 keywords using AI!")

model = KeyBERT()

text = st.text_area("Paste your text here:", height=200)

if st.button("Extract Keywords"):
    if text.strip() == "":
        st.warning("Please paste some text first!")
    else:
        keywords = model.extract_keywords(text, top_n=5)
        st.success("Done! Here are your top 5 keywords:")
        for i, (word, score) in enumerate(keywords, 1):
            st.write(f"**{i}. {word}** → Relevance: {round(score * 100)}%")