import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASETS
# ==========================

aapl = pd.read_csv("stocks/AAPL.csv")
msft = pd.read_csv("stocks/MSFT.csv")
amzn = pd.read_csv("stocks/AMZN.csv")
tsla = pd.read_csv("stocks/TSLA.csv")

# ==========================
# DATE CONVERSION
# ==========================

for df in [aapl, msft, amzn, tsla]:
    df["Date"] = pd.to_datetime(df["Date"])

# ==========================
# DATA INFORMATION
# ==========================

print("\nApple Dataset Shape:")
print(aapl.shape)

print("\nMicrosoft Dataset Shape:")
print(msft.shape)

print("\nAmazon Dataset Shape:")
print(amzn.shape)

print("\nTesla Dataset Shape:")
print(tsla.shape)

# ==========================
# CLOSING PRICE COMPARISON
# ==========================

plt.figure(figsize=(12,6))

plt.plot(aapl["Date"], aapl["Close"], label="Apple")
plt.plot(msft["Date"], msft["Close"], label="Microsoft")
plt.plot(amzn["Date"], amzn["Close"], label="Amazon")
plt.plot(tsla["Date"], tsla["Close"], label="Tesla")

plt.title("Closing Price Comparison")

plt.xlabel("Date")
plt.ylabel("Closing Price")

plt.legend()

plt.savefig("closing_price_comparison.png")

plt.show()

# ==========================
# VOLUME COMPARISON
# ==========================

plt.figure(figsize=(12,6))

plt.plot(aapl["Date"], aapl["Volume"], label="Apple")
plt.plot(msft["Date"], msft["Volume"], label="Microsoft")
plt.plot(amzn["Date"], amzn["Volume"], label="Amazon")
plt.plot(tsla["Date"], tsla["Volume"], label="Tesla")

plt.title("Trading Volume Comparison")

plt.xlabel("Date")
plt.ylabel("Volume")

plt.legend()

plt.savefig("volume_comparison.png")

plt.show()

# ==========================
# MOVING AVERAGE
# ==========================

aapl["MA20"] = aapl["Close"].rolling(20).mean()
msft["MA20"] = msft["Close"].rolling(20).mean()
amzn["MA20"] = amzn["Close"].rolling(20).mean()
tsla["MA20"] = tsla["Close"].rolling(20).mean()

plt.figure(figsize=(12,6))

plt.plot(aapl["Date"], aapl["MA20"], label="Apple")
plt.plot(msft["Date"], msft["MA20"], label="Microsoft")
plt.plot(amzn["Date"], amzn["MA20"], label="Amazon")
plt.plot(tsla["Date"], tsla["MA20"], label="Tesla")

plt.title("20-Day Moving Average Comparison")

plt.xlabel("Date")
plt.ylabel("Moving Average")

plt.legend()

plt.savefig("moving_average_comparison.png")

plt.show()

# ==========================
# SUMMARY TABLE
# ==========================

summary = pd.DataFrame({
    "Company": [
        "Apple",
        "Microsoft",
        "Amazon",
        "Tesla"
    ],
    "Latest Close Price": [
        aapl["Close"].iloc[-1],
        msft["Close"].iloc[-1],
        amzn["Close"].iloc[-1],
        tsla["Close"].iloc[-1]
    ]
})

print("\nSummary Table:")
print(summary)

summary.to_csv(
    "stock_analysis_result.csv",
    index=False
)

print("\nProject Completed Successfully!")