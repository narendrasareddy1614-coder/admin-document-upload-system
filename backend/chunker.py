import nltk
nltk.download('punkt')

def chunk_text(text):
    return nltk.sent_tokenize(text)