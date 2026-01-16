import pandas as pd
import nltk
import re
from nltk.corpus import stopwords

nltk.download('stopwords')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

def load_and_preprocess():
    data = pd.read_csv("data/dataset.csv")
    data['clean_text'] = data['text'].apply(clean_text)
    return data