import pandas as pd
import urllib.request
import os

# Create data directory
if not os.path.exists('data'):
    os.makedirs('data')

# Download a sample movie reviews dataset
url = "https://raw.githubusercontent.com/Ankit152/IMDB-sentiment-analysis/master/IMDB-Dataset.csv"
filename = "data/movie_reviews.csv"

print("Downloading dataset...")
try:
    urllib.request.urlretrieve(url, filename)
    print("Dataset downloaded successfully!")
    
    # Load and display basic info about the dataset
    df = pd.read_csv(filename)
    print(f"\nDataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"\nFirst few rows:")
    print(df.head())
    
except Exception as e:
    print(f"Error downloading dataset: {e}")
    print("We'll create a sample dataset instead...")
