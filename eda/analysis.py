import pandas as pd
import matplotlib.pyplot as plt
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "raw_products.csv")

df = pd.read_csv(DATA_FILE)

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# Clean price column
df["price"] = (
    df["price"]
    .astype(str)
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)


# Summary statistics
print("\nSummary statistics:")
print(df.describe())

# Top ratings
rating_counts = df["rating"].value_counts()

plt.figure()
rating_counts.plot(kind="bar")
plt.title("Book Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()

# Price distribution
plt.figure()
df["price"].hist(bins=20)
plt.title("Book Price Distribution")
plt.xlabel("Price ($)")
plt.ylabel("Frequency")
plt.show()

# Average price per rating
avg_price_by_rating = df.groupby("rating")["price"].mean()

plt.figure()
avg_price_by_rating.plot(kind="bar")
plt.title("Average Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price ($)")
plt.show()
