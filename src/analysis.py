# src/analysis.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt

def text_to_signal(input_path):
    df = pd.read_parquet(input_path)
    vectorizer = TfidfVectorizer(max_features=1000)
    tfidf_matrix = vectorizer.fit_transform(df['content'])
    return tfidf_matrix

def plot_signals(tfidf_matrix):
    plt.figure(figsize=(10, 6))
    plt.plot(tfidf_matrix.sum(axis=0).A1)
    plt.title("TF-IDF Signal Aggregation")
    plt.show()

if __name__ == "__main__":
    tfidf_matrix = text_to_signal('../data/processed/cleaned_tweets.parquet')
    plot_signals(tfidf_matrix)
