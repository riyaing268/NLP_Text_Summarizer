# 📝 NLP Text Summarizer

<p align="center">
  <b>Less text. More meaning.</b>
</p>

<p align="center">
  An interactive NLP-powered web application that transforms lengthy text into concise, meaningful summaries.
</p>

## 🌟 Overview

NLP Text Summarizer is a Python-based web application built using Streamlit and Natural Language Processing techniques.

It uses an extractive text summarization approach based on word frequency to identify important sentences and generate shorter summaries.

## ✨ Features

- 📝 Enter lengthy text for summarization.
- 🎚️ Customize summary length from 10% to 80%.
- ⚡ Generate summaries instantly.
- 📊 Compare original and summarized word counts.
- 📉 View text reduction percentage.
- 📋 Copy generated summaries.
- 📥 Download summaries as text files.
- 🎨 Clean and interactive Streamlit interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application interface |
| NLTK | Natural Language Processing |
| Counter | Word frequency analysis |
| Regular Expressions | Text processing |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/riyaing268/NLP_Text_Summarizer.git
```

### 2. Navigate to the project folder

```bash
cd NLP_Text_Summarizer
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. User enters the original text.
2. The application splits the text into sentences.
3. NLTK stopwords are removed during word-frequency analysis.
4. Important words are identified using frequency scores.
5. Each sentence receives a score based on its meaningful words.
6. The highest-scoring sentences are selected according to the chosen summary length.
7. The final summary is displayed.

## 📸 Application Preview

_Add screenshots of your application here._

## 👩‍💻 Developer

**Riya Ingale**

AI & Data Science Engineering Student

[LinkedIn](https://www.linkedin.com/in/riya-ingale-7534a732a/) | [GitHub](https://github.com/riyaing268)

## ⭐ Support

If you find this project interesting, don't forget to give this repository a star!

---

*Built with Python, Streamlit and NLP.*

