import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# Load Dataset

df = pd.read_csv(
    "twitter_training.csv",
    header=None
)

# Add Column Names

df.columns = [
    "ID",
    "Entity",
    "Sentiment",
    "Text"
]

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# Remove Missing Values

df = df.dropna()

# Keep Only Main Classes

df = df[
    df["Sentiment"].isin(
        ["Positive","Negative","Neutral"]
    )
]

print("\nSentiment Count:")
print(
    df["Sentiment"].value_counts()
)

# Graph 1

df["Sentiment"].value_counts().plot(
    kind="bar"
)

plt.title(
    "Actual Sentiment Distribution"
)

plt.xlabel("Sentiment")
plt.ylabel("Count")

plt.savefig(
    "sentiment_distribution.png"
)

plt.show()

# TextBlob Analysis

def get_polarity(text):

    return TextBlob(
        str(text)
    ).sentiment.polarity

df["Polarity"] = df["Text"].apply(
    get_polarity
)

# Prediction Function

def predict_sentiment(score):

    if score > 0:
        return "Positive"

    elif score < 0:
        return "Negative"

    else:
        return "Neutral"

df["Predicted"] = df[
    "Polarity"
].apply(
    predict_sentiment
)

print("\nPredicted Counts:")
print(
    df["Predicted"]
    .value_counts()
)

# Pie Chart

df["Predicted"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title(
    "Predicted Sentiment Distribution"
)

plt.ylabel("")

plt.savefig(
    "predicted_sentiment_pie.png"
)

plt.show()

# Save Final File

df.to_csv(
    "sentiment_result.csv",
    index=False
)

print(
    "\nProject Completed Successfully!"
)