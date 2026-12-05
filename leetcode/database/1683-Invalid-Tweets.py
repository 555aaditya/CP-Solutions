import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    tweet = tweets[tweets['content'].str.len() > 15][['tweet_id']]
    return tweet