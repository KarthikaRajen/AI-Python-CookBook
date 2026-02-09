import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()

messages = {
    "I love this product! It's awesome!",
    "This is a terrible product",
    "I ate a sandwich"
}

scores = []

for message in messages:
    scores.append({"message":message, 'score': sia.polarity_scores(message)['compound']})

print(scores)