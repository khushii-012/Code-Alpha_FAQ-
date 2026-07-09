"""
CodeAlpha_FAQChatbot
An FAQ chatbot for IT Industry Skills, built with Streamlit.
Uses NLTK for preprocessing and TF-IDF + cosine similarity for matching.

Run with:  streamlit run app.py
"""

import streamlit as st
from matcher import FAQMatcher

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="IT Skills FAQ Bot",
    page_icon="💬",
    layout="centered"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=DM+Sans:wght@400;500;600;700&display=swap');

    html, body, .stApp, [class^="st-"] {
        color: #5C4033;
    }

    .stApp {
        background: linear-gradient(180deg, #FFF8F3 0%, #FDF2EC 100%) !important;
        font-family: 'DM Sans', sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.4rem;
        font-weight: 800;
        text-align: center;
        color: #5C4033 !important;
        margin-bottom: 0.2rem;
    }

    .hero-sub {
        text-align: center;
        color: #A9887A !important;
        font-size: 0.92rem;
        margin-bottom: 1.6rem;
    }

    /* Chat message bubbles */
    div[data-testid="stChatMessage"] {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 0.4rem 0.6rem;
        box-shadow: 0 4px 14px rgba(197, 155, 128, 0.10);
        margin-bottom: 0.6rem;
    }

    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] div,
    div[data-testid="stChatMessage"] span {
        color: #5C4033 !important;
    }

    .match-meta {
        font-size: 0.72rem;
        color: #C9A896 !important;
        margin-top: 0.4rem;
        font-style: italic;
    }

    .suggestion-chip {
        display: inline-block;
        background: #FBF0E8;
        border: 1px solid #F0DDD0;
        border-radius: 20px;
        padding: 0.35rem 0.9rem;
        margin: 0.2rem 0.3rem 0.2rem 0;
        font-size: 0.82rem;
        color: #8A6552 !important;
    }

    div.stButton > button {
        background: linear-gradient(135deg, #E8B4A0 0%, #D9977E 100%) !important;
        color: white !important;
        border-radius: 20px;
        border: none;
        font-family: 'DM Sans', sans-serif;
        font-weight: 600;
        font-size: 0.82rem;
        padding: 0.35rem 1rem;
    }

    .footer-note {
        text-align: center;
        color: #C9A896 !important;
        font-size: 0.78rem;
        margin-top: 1.6rem;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- LOAD MATCHER (cached so it doesn't rebuild on every rerun) ----------
@st.cache_resource
def load_matcher():
    return FAQMatcher(similarity_threshold=0.25)

matcher = load_matcher()

# ---------- HEADER ----------
st.markdown('<div class="hero-title">💬 IT Skills FAQ Bot</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Ask me anything about skills, careers, and roles in the IT industry.</div>', unsafe_allow_html=True)

# ---------- SESSION STATE FOR CHAT HISTORY ----------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! 👋 Ask me about programming languages, cloud, cybersecurity, data science, career switching, interview prep, and more.",
            "meta": None
        }
    ]

# ---------- SAMPLE QUESTION CHIPS (only shown before first real question) ----------
SAMPLE_QUESTIONS = [
    "Python or Java, which should I learn first?",
    "What skills do I need for cybersecurity?",
    "How do I prepare for a technical interview?",
    "What is the difference between AI, ML, and deep learning?",
]

if len(st.session_state.messages) == 1:
    st.markdown("**Try asking:**")
    cols = st.columns(2)
    for i, sample in enumerate(SAMPLE_QUESTIONS):
        with cols[i % 2]:
            if st.button(sample, key=f"sample_{i}"):
                st.session_state.pending_query = sample

# ---------- RENDER CHAT HISTORY ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("meta"):
            st.markdown(f'<div class="match-meta">{msg["meta"]}</div>', unsafe_allow_html=True)

# ---------- HANDLE INPUT ----------
user_query = st.chat_input("Type your question here...")

# Sample chip clicks route through the same handling path
if "pending_query" in st.session_state:
    user_query = st.session_state.pop("pending_query")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query, "meta": None})

    answer, matched_question, score = matcher.get_best_match(user_query)

    if answer:
        meta = f"Matched: \"{matched_question}\" · similarity {score:.2f}"
        st.session_state.messages.append({"role": "assistant", "content": answer, "meta": meta})
    else:
        top_matches = matcher.get_top_matches(user_query, top_n=3)
        suggestions = "\n".join(f"- {q}" for q, a, s in top_matches if s > 0.05)
        if suggestions:
            fallback = (
                "I'm not confident I have an exact answer for that. Did you mean one of these?\n\n"
                f"{suggestions}"
            )
        else:
            fallback = (
                "I don't have an answer for that yet — I'm focused on IT industry skills, "
                "careers, and technologies. Try rephrasing, or ask about programming languages, "
                "cloud, cybersecurity, data science, or interview prep."
            )
        st.session_state.messages.append({"role": "assistant", "content": fallback, "meta": None})

    st.rerun()

st.markdown('<div class="footer-note">Built for CodeAlpha AI Internship — Task 2: Chatbot for FAQs (NLTK + TF-IDF cosine similarity)</div>', unsafe_allow_html=True)