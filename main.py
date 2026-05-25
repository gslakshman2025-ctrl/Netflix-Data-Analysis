import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"C:\Users\gslak\OneDrive\Desktop\data_analys\archive\netflix_titles.csv"
)

print(df.head())

print(df.info())

print(df.isnull().sum())

df.drop_duplicates(inplace=True)

df['director'] = df['director'].fillna('Unknown')

df['country'] = df['country'].fillna('Unknown')

# Chart 1
df['type'].value_counts().plot(kind='bar')

plt.title('Movies vs TV Shows')

plt.xlabel('Type')

plt.ylabel('Count')

plt.savefig('movies_vs_tvshows.png')

plt.show()

# Chart 2
df['country'].value_counts().head(10).plot(kind='bar')

plt.title('Top 10 Countries')

plt.xlabel('Country')

plt.ylabel('Content Count')

plt.savefig('top_countries.png')

plt.show()

# Chart 3
df['release_year'].value_counts().sort_index().plot(kind='line')

plt.title('Netflix Release Trend')

plt.xlabel('Year')

plt.ylabel('Releases')

plt.savefig('release_trend.png')

plt.show()