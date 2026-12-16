
import re
import streamlit as st
from collections import Counter
from nltk.corpus import stopwords
import nltk

# Download required NLP data
nltk.download("stopwords", quiet=True)
STOP_WORDS = set(stopwords.words("english"))

st.set_page_config(
    page_title="NLP Text Summarizer",
    page_icon="📝",
    layout="centered"
)

st.title("📝 NLP-Based Text Summarization System")
st.write("Convert long articles into short, meaningful summaries.")

def summarize_text(text, percentage):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s for s in sentences if s.strip()]

    if len(sentences) < 2:
        return "Please enter at least two sentences."

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    useful_words = [
        w for w in words if w not in STOP_WORDS
    ]

    if not useful_words:
        return "No meaningful words found."

    frequencies = Counter(useful_words)
    max_frequency = max(frequencies.values())

    for word in frequencies:
        frequencies[word] /= max_frequency

    scores = []

    for sentence in sentences:
        sentence_words = re.findall(
            r'\b[a-zA-Z]+\b', sentence.lower()
        )
        meaningful = [
            w for w in sentence_words if w not in STOP_WORDS
        ]

        score = (
            sum(frequencies.get(w, 0) for w in meaningful)
            / len(meaningful)
            if meaningful else 0
        )
        scores.append(score)

    count = max(
        1, min(len(sentences),
               round(len(sentences) * percentage / 100))
    )

    selected = sorted(
        sorted(range(len(sentences)),
               key=lambda i: scores[i],
               reverse=True)[:count]
    )

    return " ".join(sentences[i] for i in selected)


text = st.text_area(
    "Paste your article here:",
    height=220,
    placeholder="Enter a paragraph or long article..."
)

percentage = st.slider(
    "Summary length (%)", 10, 80, 30, step=10
)

if st.button("✨ Summarize Text", type="primary"):
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        summary = summarize_text(text, percentage)

        st.subheader("Generated Summary")
        st.write(summary)

        st.metric("Original Word Count", len(text.split()))
        st.metric("Summary Word Count", len(summary.split()))

        st.download_button(
            "Download Summary",
            data=summary,
            file_name="summary.txt",
            mime="text/plain"
        )