
import re
import streamlit as st
import nltk
import streamlit.components.v1 as components
import json
from collections import Counter
from nltk.corpus import stopwords


# ---------- Page setup ----------
st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- NLP setup ----------
@st.cache_resource
def load_stopwords():
    nltk.download("stopwords", quiet=True)
    return set(stopwords.words("english"))

STOP_WORDS = load_stopwords()


def summarize_text(text, percentage):
    if not text.strip():
        return ""

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    if len(sentences) < 2:
        return "Please enter at least two sentences."

    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    useful_words = [w for w in words if w not in STOP_WORDS]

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
        1,
        min(
            len(sentences),
            round(len(sentences) * percentage / 100)
        )
    )

    selected = sorted(
        sorted(
            range(len(sentences)),
            key=lambda i: scores[i],
            reverse=True
        )[:count]
    )

    return " ".join(sentences[i] for i in selected)


# ---------- Custom design ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #f8f9ff 0%, #f0f3ff 100%);
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.brand {
    color: #6558d3;
    font-size: 18px;
    font-weight: 800;
    letter-spacing: -0.5px;
}

.hero {
    text-align: center;
    padding: 35px 10px 25px 10px;
}

.hero h1 {
    color: #202342;
    font-size: clamp(30px, 4vw, 46px);
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 14px;
}

.hero p {
    color: #6d7189;
    font-size: 16px;
    line-height: 1.8;
}

.pill {
    display: inline-block;
    background: #e9e7ff;
    color: #6254c7;
    border-radius: 30px;
    padding: 7px 14px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 15px;
}

.panel-title {
    font-size: 19px;
    color: #262746;
    font-weight: 750;
    margin-bottom: 4px;
}

.panel-subtitle {
    font-size: 13px;
    color: #8589a0;
    margin-bottom: 18px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.94);
    border: 1px solid #e5e7f3;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 8px 28px rgba(47,48,90,0.045);
}

.stTextArea textarea {
    background: #fafaff;
    border: 1px solid #e0e3f1;
    border-radius: 12px;
    color: #292b48;
    font-size: 14px;
    line-height: 1.7;
}

.stTextArea textarea:focus {
    border-color: #786be0;
    box-shadow: 0 0 0 1px #786be0;
}

.stButton button {
    background: linear-gradient(90deg, #6958db, #8c64e9);
    color: white;
    border: none;
    border-radius: 11px;
    min-height: 45px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton button:hover {
    color: white;
    border: none;
    filter: brightness(1.06);
}

.metric-label {
    color: #81849c;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #292b4c;
    font-size: 25px;
    font-weight: 800;
}

.summary-box {
    background: #f7f6ff;
    border: 1px solid #e4e0ff;
    border-radius: 13px;
    padding: 20px;
    color: #343451;
    line-height: 1.9;
    font-size: 15px;
    min-height: 130px;
}

.footer {
    text-align: center;
    color: #999bb0;
    font-size: 12px;
    padding: 30px 0 5px 0;
}

#MainMenu, footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------- Header ----------


st.markdown("""
<div class="hero">
    <div class="pill">✦ POWERED BY NATURAL LANGUAGE PROCESSING</div>
    <h1>Less text. More meaning.</h1>
    <p>Turn lengthy articles into clear, concise summaries in seconds.<br>
    Paste your content, choose your summary length, and let NLP do the work.</p>
</div>
""", unsafe_allow_html=True)


# ---------- Main workspace ----------
left, right = st.columns(2, gap="large")

with left:
    with st.container(border=True):
        st.markdown(
            '<div class="panel-title">📄 Your original text</div>'
            '<div class="panel-subtitle">Paste the article you want to summarize.</div>',
            unsafe_allow_html=True
        )

        text = st.text_area(
            "Original text",
            height=260,
            placeholder="Paste your article, notes, or paragraphs here...",
            label_visibility="collapsed",
            key="source_text"
        )

        original_words = len(text.split())

        st.caption(f"📝 {original_words} words entered")

        percentage = st.slider(
            "Summary length",
            min_value=10,
            max_value=80,
            value=30,
            step=10,
            format="%d%%"
        )

        summarize_clicked = st.button(
            "✦  Generate Summary",
            use_container_width=True,
            type="primary"
        )

with right:
    with st.container(border=True):
        st.markdown(
            '<div class="panel-title">✨ Your summary</div>'
            '<div class="panel-subtitle">Your key information, made concise.</div>',
            unsafe_allow_html=True
        )

        if summarize_clicked:
            if not text.strip():
                st.warning("Please paste some text first.")
            elif len(text.split()) < 10:
                st.warning("Please enter at least 10 words.")
            else:
                with st.spinner("Analyzing your text..."):
                    summary = summarize_text(text, percentage)

                if summary.startswith("Please enter") or summary.startswith("No meaningful"):
                    st.warning(summary)
                else:
                    st.session_state["summary_result"] = summary

        summary_result = st.session_state.get("summary_result", "")

        if summary_result:
            st.markdown(
                f'<div class="summary-box">{summary_result}</div>',
                unsafe_allow_html=True
            )

            summary_words = len(summary_result.split())
            reduction = (
                (1 - summary_words / original_words) * 100
                if original_words else 0
            )

            st.write("")
            m1, m2 = st.columns(2)

            with m1:
                st.markdown(
                    f'<div class="metric-label">ORIGINAL WORDS</div>'
                    f'<div class="metric-value">{original_words}</div>',
                    unsafe_allow_html=True
                )

            with m2:
                st.markdown(
                    f'<div class="metric-label">SUMMARY WORDS</div>'
                    f'<div class="metric-value">{summary_words}</div>',
                    unsafe_allow_html=True
                )

            st.caption(f"Your text is approximately {reduction:.1f}% shorter.")

            st.download_button(
                "⬇  Download Summary",
                data=summary_result,
                file_name="summary.txt",
                mime="text/plain",
                use_container_width=True
            )

if summary_result:
    components.html(
        f"""
        <button onclick="copySummary()"
        style="
            background: linear-gradient(90deg, #6955e7, #9360eb);
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 10px;
            font-size: 14px;
            font-weight: bold;
            cursor: pointer;
            width: 100%;
        ">
            📋 Copy Summary
        </button>

        <textarea id="summaryText" style="position:absolute;left:-9999px;">
        {json.dumps(summary_result)[1:-1]}
        </textarea>

        <script>
        function copySummary() {{
            const text = document.getElementById("summaryText").value;
            navigator.clipboard.writeText(text).then(() => {{
                alert("Summary copied successfully!");
            }}).catch(() => {{
                alert("Copy was blocked by your browser. Please select and copy the summary manually.");
            }});
        }}
        </script>
        """,
        height=55,
    )

    st.code(summary_result, language=None)
else:
     st.markdown("""
            <div class="summary-box">
                <br>
                <div style="text-align:center;font-size:35px;">✧</div>
                <div style="text-align:center;font-weight:700;">
                    Your summary will appear here
                </div>
                <div style="text-align:center;color:#8589a0;font-size:13px;">
                    Add your text on the left and click Generate Summary.
                </div>
                <br>
            </div>
            """, unsafe_allow_html=True)


# ---------- Footer ----------
st.markdown("""
<div class="footer">
    NLP MINI PROJECT · EXTRACTIVE TEXT SUMMARIZATION
</div>
""", unsafe_allow_html=True)