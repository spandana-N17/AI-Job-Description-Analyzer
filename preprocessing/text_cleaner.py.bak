import re

def clean_text(text, remove_urls=True, remove_emails=True):
    """
    Cleans and normalizes job description text.
    """
    if not text:
        return ""

    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    # Optional: Remove URLs
    if remove_urls:
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)

    # Optional: Remove Emails
    if remove_emails:
        text = re.sub(r'\S+@\S+', '', text)

    # Convert to lowercase
    text = text.lower()

    # Remove special characters but keep essential punctuation
    text = re.sub(r'[^a-zA-Z0-9\s.,?!]', '', text)

    # Final whitespace cleanup after character removal
    text = re.sub(r'\s+', ' ', text).strip()

    return text
