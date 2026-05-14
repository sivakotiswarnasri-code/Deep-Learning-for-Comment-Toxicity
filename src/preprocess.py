import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

stop_words = set(ENGLISH_STOP_WORDS)


def clean_text(text):

    text = str(text).lower()

    # Remove special characters
    text = re.sub(r'[^a-zA-Z]', ' ', text)

    # Split words
    words = text.split()

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    # Join words
    text = " ".join(words)

    return text

if __name__ == "__main__":
    sample = "Hello!! This is a TEST sentence."
    print(clean_text(sample))