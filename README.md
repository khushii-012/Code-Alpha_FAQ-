# 💬 IT Skills FAQ Bot

A chatbot that answers frequently asked questions about **skills, careers, and technologies in the IT industry** — programming languages, cloud computing, cybersecurity, data science, career switching, interview prep, and more.

Built for the **CodeAlpha AI Internship — Task 2: Chatbot for FAQs**.

## Features

- 35+ curated FAQs across programming languages, cloud, AI/ML, cybersecurity, soft skills, web development, career roles, and interview prep
- Text preprocessing using **NLTK**: tokenization, stopword removal, lemmatization
- Question matching using **TF-IDF vectorization + cosine similarity** (via scikit-learn)
- **AI fallback via OpenRouter API**: if a question doesn't confidently match anything in the FAQ dataset, the bot asks a free-tier LLM (Mistral-7B-instruct) instead of just saying "I don't know" — so it isn't limited to only pre-written answers
- Every answer is clearly labeled **📚 From FAQ dataset** or **🤖 AI-generated**, so it's obvious which answers are grounded in the curated dataset vs. generated live
- A confidence threshold so the bot doesn't guess wildly on unrelated questions before falling back to AI
- Simple chat-style UI built with Streamlit's native chat components
- Clickable sample questions to get started quickly
- **Clear Chat button** to reset the conversation and start over

## Tech Stack

- **Frontend/UI:** Streamlit (`st.chat_message`, `st.chat_input`)
- **NLP Preprocessing:** NLTK (tokenization, stopword removal, lemmatization)
- **Matching Engine:** scikit-learn (`TfidfVectorizer`, `cosine_similarity`)
- **AI Fallback:** OpenRouter API (Mistral-7B-instruct, free tier)

## How It Works

1. All FAQ questions are preprocessed once at startup: lowercased, tokenized, stripped of punctuation and stopwords, then lemmatized (e.g., "learning" → "learn").
2. A TF-IDF vectorizer is fit on these preprocessed questions, turning each one into a numeric vector based on word importance.
3. When a user asks a question, it goes through the same preprocessing, then gets vectorized and compared against every FAQ question using cosine similarity.
4. The highest-scoring match is returned as the answer — but only if its similarity score clears a threshold (0.25).
5. **If nothing clears the threshold**, the question is sent to OpenRouter's free Mistral-7B-instruct model instead, so the bot can still attempt an answer for questions outside the fixed dataset — clearly labeled as AI-generated rather than passed off as a curated FAQ answer.

## Project Structure

```
faq_chatbot/
├── app.py            # Streamlit UI and chat logic
├── matcher.py         # NLTK preprocessing + TF-IDF/cosine similarity matching engine
├── ai_fallback.py      # OpenRouter API call for questions outside the FAQ dataset
├── faq_data.py         # The FAQ question-answer dataset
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

3. (Optional, for AI fallback) Get a free API key at [openrouter.ai/keys](https://openrouter.ai/keys) and set it as an environment variable:
   ```bash
   # Windows PowerShell
   $env:OPENROUTER_API_KEY="sk-or-your-key-here"

   # macOS/Linux
   export OPENROUTER_API_KEY="sk-or-your-key-here"
   ```
   Without this key, the FAQ matching still works fully — only the AI fallback for out-of-dataset questions will show a message asking you to configure it.

4. Run the app:
   ```bash
   streamlit run app.py
   ```

5. Open the local URL Streamlit gives you (usually `http://localhost:8501`).

The first run will automatically download the required NLTK data (punkt, stopwords, wordnet) — this needs an internet connection once, then works offline.

## Notes

- The FAQ-matching layer is intentionally conservative — if your question doesn't closely match anything in the dataset, it's routed to the AI fallback rather than guessing.
- The similarity threshold (0.25) can be tuned in `matcher.py` if you want the bot to rely on the FAQ dataset more or less strictly before falling back to AI.
- Never commit your API key to GitHub — keep it as an environment variable, not hardcoded in the source.

## Author

Khushi — built as part of the CodeAlpha Artificial Intelligence Internship.