from textblob import TextBlob

def get_sentiment_score(text):

    score = TextBlob(
        text
    ).sentiment.polarity

    return round(score, 2)