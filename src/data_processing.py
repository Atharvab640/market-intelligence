# src/data_processing.py
import pandas as pd

def clean_data(input_path, output_path):
    df = pd.read_parquet(input_path)
    df.drop_duplicates(subset=['content'], inplace=True)
    df['content'] = df['content'].str.replace(r'[^A\w\s]', '', regex=True)
    df.to_parquet(output_path, index=False)

if __name__ == "__main__":
    clean_data(
        input_path='../data/raw/tweets.parquet',
        output_path='../data/processed/cleaned_tweets.parquet'
    )
