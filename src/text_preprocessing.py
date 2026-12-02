
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

# Preserve negation words that affect sentiment
NEGATION_WORDS = {"no", "not", "nor", "never", "neither"}

# Create a stop-word set without negation words
STOP_WORDS = set(ENGLISH_STOP_WORDS) - NEGATION_WORDS


def clean_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Remove punctuation and special characters
    text = re.sub(r"[^a-z\s]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def remove_stopwords(text):
    # Remove common words while preserving negations
    words = text.split()
    filtered_words = [
        word for word in words if word not in STOP_WORDS
    ]

    return " ".join(filtered_words)


def preprocess_text(text):
    # Apply all text preprocessing steps
    cleaned_text = clean_text(text)
    processed_text = remove_stopwords(cleaned_text)

    return processed_text
