import re
from collections import Counter

# Common stop words
STOP_WORDS = {
    "a", "an", "the", "is", "are", "am", "was", "were",
    "to", "of", "for", "and", "in", "on", "at", "by",
    "with", "from", "this", "that", "these", "those",
    "it", "its", "be", "as", "or", "if", "into", "about"
}


def clean_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = re.sub(r'[^a-z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    # Remove stop words
    words = text.split()

    
    filtered_words = [
    word
    for word in words
    if word not in STOP_WORDS
    and len(word) > 2
    and not word.isdigit()
    ]

    return " ".join(filtered_words)


def word_frequency(text):

    words = text.split()

    frequency = Counter(words)

    return frequency