# 💬 IT Skills FAQ Bot

A chatbot that answers frequently asked questions about **skills, careers, and technologies in the IT industry** — programming languages, cloud computing, cybersecurity, data science, career switching, interview prep, and more.

Built for the **CodeAlpha AI Internship — Task 2: Chatbot for FAQs**.

## Features

- 35+ curated FAQs across programming languages, cloud, AI/ML, cybersecurity, soft skills, web development, career roles, and interview prep
- Text preprocessing using **NLTK**: tokenization, stopword removal, lemmatization
- Question matching using **TF-IDF vectorization + cosine similarity** (via scikit-learn)
- A confidence threshold so the bot doesn't guess wildly on unrelated questions — instead it either suggests close matches or admits it doesn't know
- Simple chat-style UI built with Streamlit's native chat components
- Clickable sample questions to get started quickly

## Tech Stack

- **Frontend/UI:** Streamlit (`st.chat_message`, `st.chat_input`)
- **NLP Preprocessing:** NLTK (tokenization, stopword removal, lemmatization)
- **Matching Engine:** scikit-learn (`TfidfVectorizer`, `cosine_similarity`)

## How It Works

1. All FAQ questions are preprocessed once at startup: lowercased, tokenized, stripped of punctuation and stopwords, then lemmatized (e.g., "learning" → "learn").
2. A TF-IDF vectorizer is fit on these preprocessed questions, turning each one into a numeric vector based on word importance.
3. When a user asks a question, it goes through the same preprocessing, then gets vectorized and compared against every FAQ question using cosine similarity.
4. The highest-scoring match is returned as the answer — but only if its similarity score clears a threshold (0.25). Below that, the bot either suggests close alternatives or says it doesn't know, rather than confidently giving a wrong answer.

## Project Structure

```
faq_chatbot/
├── app.py           # Streamlit UI and chat logic
├── matcher.py       # NLTK preprocessing + TF-IDF/cosine similarity matching engine
├── faq_data.py       # The FAQ question-answer dataset
└── requirements.txt
```

## How to Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/khushii-012/CodeAlpha_FAQChatbot.git
   cd CodeAlpha_FAQChatbot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

4. Open the local URL Streamlit gives you (usually `http://localhost:8501`).

The first run will automatically download the required NLTK data (punkt, stopwords, wordnet) — this needs an internet connection once, then works offline.

## Notes

- This bot only answers questions related to its FAQ dataset (IT industry skills). It's intentionally conservative — if your question doesn't closely match anything in the dataset, it says so rather than fabricating an answer.
- The similarity threshold (0.25) can be tuned in `matcher.py` if you want the bot to be more or less strict about what counts as a match.

## Author

Khushi — built as part of the CodeAlpha Artificial Intelligence Internship.