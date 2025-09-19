# src/data_collection.py
import snscrape.modules.twitter as sntwitter
import pandas as pd
import time
import logging

logging.basicConfig(filename='../logs/app.log', level=logging.INFO)

def scrape_tweets(hashtags, max_tweets=2000):
    tweets = []
    for hashtag in hashtags:
        query = f"#{hashtag} since:2023-10-01 until:2023-10-02"
        for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
            if i >= max_tweets:
                break
            tweets.append({
                'username': tweet.user.username,
                'timestamp': tweet.date,
                'content': tweet.content,
                'likes': tweet.likeCount,
                'retweets': tweet.retweetCount,
                'replies': tweet.replyCount,
                'mentions': tweet.mentionedUsers,
                'hashtags': tweet.hashtags
            })
            time.sleep(0.1)  # Avoid rate limits
    return pd.DataFrame(tweets)

if __name__ == "__main__":
    hashtags = ['nifty50', 'sensex', 'intraday', 'banknifty']
    df = scrape_tweets(hashtags)
    df.to_parquet('../data/raw/tweets.parquet', index=False)
    logging.info("Tweets scraped and saved.")
