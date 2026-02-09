import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from src.nlp.preprocess import clean_text

def run_sentiment_analysis():
    df = pd.read_csv("data/customer_feedback.csv")

    df['cleaned'] = df['feedback'].apply(clean_text)

    df['label'] = df['sentiment'].map({
        'positive': 1,
        'negative': 0
    })

    vectorizer = TfidfVectorizer(max_features=300)
    X = vectorizer.fit_transform(df['cleaned'])
    y = df['label']

    model = LogisticRegression()
    model.fit(X, y)

    predictions = model.predict(X)

    df['predicted_sentiment'] = [
        'positive' if p == 1 else 'negative'
        for p in predictions
    ]

    print("Sentiment Analysis Results:")
    print(df[['feedback', 'predicted_sentiment']])

    return df
