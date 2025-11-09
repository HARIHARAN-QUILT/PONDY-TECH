import pandas as pd
from google_play_scraper import app, reviews, Sort

app_id = 'com.whatsapp'

app_info = app(app_id, lang='en', country='us')

# Only use existing keys
columns_to_keep = [
    "title", "description", "summary", "score", "ratings", "reviews",
    "installs", "price", "currency", "developer", "inAppProductPrice",
    "genre", "contentRating", "version", "released", "updated",
    "appId", "url"
]

app_info_df = pd.DataFrame([app_info])[columns_to_keep]

# Get reviews
all_reviews, _ = reviews(
    app_id,
    lang='en',
    country='us',
    sort=Sort.MOST_RELEVANT,
    count=500
)

reviews_df = pd.DataFrame(all_reviews)

# Merge app info and reviews
app_info_df['key'] = 0
reviews_df['key'] = 0
app_reviews = app_info_df.merge(reviews_df, on='key', how='outer').drop(columns="key")

# Rename columns
app_reviews.rename(columns={
    "score_x": "app_rating",
    "score_y": "review_rating"
}, inplace=True)

# Save to Excel
app_reviews.to_excel("app_reviews.xlsx", index=False, engine='xlsxwriter')

print("Excel saved successfully")
