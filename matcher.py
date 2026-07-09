"""
matcher.py
Handles text preprocessing (NLTK) and FAQ matching (TF-IDF + cosine similarity).
"""

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string

from faq_data import FAQ_DATA

# ---------- ONE-TIME NLTK SETUP ----------
def ensure_nltk_data():
    """Download required NLTK data if not already present."""
    resources = {
        "tokenizers/punkt": "punkt",
        "tokenizers/punkt_tab": "punkt_tab",
        "corpora/stopwords": "stopwords",
        "corpora/wordnet": "wordnet",
    }
    for path, name in resources.items():
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, quiet=True)

ensure_nltk_data()

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


def preprocess(text: str) -> str:
    """
    Clean and normalize text for matching:
    lowercase -> tokenize -> remove punctuation/stopwords -> lemmatize
    """
    text = text.lower()
    tokens = word_tokenize(text)
    cleaned_tokens = [
        LEMMATIZER.lemmatize(tok)
        for tok in tokens
        if tok not in string.punctuation and tok not in STOP_WORDS and tok.isalpha()
    ]
    return " ".join(cleaned_tokens)


class FAQMatcher:
    """
    Matches a user query against a fixed set of FAQ questions using
    TF-IDF vectorization and cosine similarity.
    """

    def __init__(self, faq_data=None, similarity_threshold: float = 0.25):
        self.faq_data = faq_data or FAQ_DATA
        self.similarity_threshold = similarity_threshold

        self.questions = [item["question"] for item in self.faq_data]
        self.answers = [item["answer"] for item in self.faq_data]

        self.processed_questions = [preprocess(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def get_best_match(self, user_query: str):
        """
        Returns (answer, matched_question, similarity_score) for the best match,
        or (None, None, 0.0) if nothing clears the similarity threshold.
        """
        processed_query = preprocess(user_query)

        if not processed_query.strip():
            return None, None, 0.0

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < self.similarity_threshold:
            return None, None, best_score

        return self.answers[best_idx], self.questions[best_idx], best_score

    def get_top_matches(self, user_query: str, top_n: int = 3):
        """Returns top N (question, answer, score) tuples, for a 'did you mean' fallback."""
        processed_query = preprocess(user_query)
        if not processed_query.strip():
            return []

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        ranked_indices = similarities.argsort()[::-1][:top_n]
        return [
            (self.questions[i], self.answers[i], similarities[i])
            for i in ranked_indices
        ]