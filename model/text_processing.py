import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLTK datasets (run once)
nltk.download('stopwords')
nltk.download('wordnet')


def preprocess(raw_text):
    # 1. Lowercase
    text = raw_text.lower()
    
    # 2. Remove punctuation and numbers
    text = re.sub(r'[^a-z\s]', '', text)  # keep only letters and spaces
    
    # 3. Remove extra spaces / line breaks
    text = " ".join(text.split())

    # 4. Remove stopwords
    stop_words = set(stopwords.words('english'))
    words = [word for word in text.split() if word not in stop_words]
    
    # 5. Lemmatization
    lemmatizer = WordNetLemmatizer()
    words = [lemmatizer.lemmatize(word) for word in words]
    
    # Join back into string
    cleaned_text = " ".join(words)
    
    return cleaned_text