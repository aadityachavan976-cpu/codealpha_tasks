
import nltk
import string
import re

from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faqs import faqs


# Download required NLTK data
nltk.download("stopwords", quiet=True)

# Load English stopwords
stop_words = set(stopwords.words("english"))


# Function to clean and process text
def preprocess_text(text):

    # Expand common AI abbreviations
    abbreviations = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "dl": "deep learning",
        "nlp": "natural language processing",
        "cv": "computer vision",
        "llm": "large language model"
    }

    # Replace abbreviations with their full forms
    for short_form, full_form in abbreviations.items():
        text = re.sub(
            r"\b" + short_form + r"\b",
            full_form,
            text,
            flags=re.IGNORECASE
        )

    # Convert text into lowercase
    text = text.lower()

    # Break text into smaller words
    words = wordpunct_tokenize(text)

    # Remove punctuation and unnecessary words
    words = [
        word for word in words
        if word not in stop_words and word not in string.punctuation
    ]

    # Join words back into a sentence
    return " ".join(words)


# Prepare FAQ questions
faq_questions = [item["question"] for item in faqs]

# Process all FAQ questions
processed_questions = [
    preprocess_text(question) for question in faq_questions
]


# Convert questions into numerical form
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(processed_questions)


# Function to find the best answer
def get_answer(user_question):

    # Process user's question
    processed_user_question = preprocess_text(user_question)

    # Convert user's question into numerical form
    user_vector = vectorizer.transform([processed_user_question])

    # Calculate similarity with stored questions
    similarities = cosine_similarity(user_vector, faq_vectors)

    # Find the most similar question
    best_match_index = similarities.argmax()

    # Get similarity score
    best_score = similarities[0][best_match_index]

    # Check whether the match is good enough
    if best_score < 0.20:
        return "I'm sorry, I couldn't find a suitable answer. Please try asking about AI or technology."

    # Return the matching answer
    return faqs[best_match_index]["answer"]
