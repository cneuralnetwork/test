import numpy as np
import nltk
from nltk.stem.porter import PorterStemmer
from nltk.tokenize import word_tokenize

# Download required NLTK resources with better error handling
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("Downloading NLTK punkt tokenizer...")
    nltk.download("punkt", quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Downloading NLTK stopwords...")
    nltk.download("stopwords", quiet=True)

stemmer = PorterStemmer()

def tokenize(sentence):
    """
    Split sentence into array of words/tokens
    """
    return word_tokenize(sentence)

def stemming(word):
    """
    Stemming = find the root form of the word
    """
    return stemmer.stem(word.lower())

def bag_of_words(tokenized_sentence, words):
    """
    Return bag of words array:
    1 for each known word that exists in the sentence, 0 otherwise
    """
    bag = np.zeros(len(words), dtype=np.float32)
    tokenized_words = [stemming(w) for w in tokenized_sentence]
    stemmed_words = [stemming(w) for w in words]
    for idx, w in enumerate(stemmed_words):
        if w in tokenized_words:
            bag[idx] = 1
    return bag


