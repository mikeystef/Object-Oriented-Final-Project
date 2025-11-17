import requests
import pandas as pd
from nltk.sentiment import SentimentIntensityAnalyzer

# Function to extract data from NY Times API
def extract_data(api_key, period='7'):
    url = f'https://api.nytimes.com/svc/mostpopular/v2/viewed/{period}.json?api-key={api_key}'
    response = requests.get(url)
    data = response.json()
    return data['results']

# Function to transform data (calculate sentiment score)
def transform_data(articles):
    sia = SentimentIntensityAnalyzer()
    for article in articles:
        title = article['title']
        # Calculates the sentiment score for each title
        sentiment_score = sia.polarity_scores(title)['compound']
        article['sentiment_score'] = sentiment_score
    return articles

# Function to load data into a CSV file
def load_data(data, filename):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)

if __name__ == "__main__":
    # My API key for NY Times
    api_key = 'CXjhA0pFVCNypjz05y6Jtks49hRZOeq6'

    # Extracting data
    articles = extract_data(api_key)

    # Transforming data
    transformed_articles = transform_data(articles)

    # Loading data into a CSV file
    csv_filename = 'nytimes_most_popular_articles_with_sentiment.csv'
    load_data(transformed_articles, csv_filename)
    #Print out showing the file name created
    print(f"Excel file named '{csv_filename}' has been created.")
