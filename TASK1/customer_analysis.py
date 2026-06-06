import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Top 10 customers by spending
top_customers = (
    df.groupby("Customer ID")["Total Amount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

# Create chart
plt.figure(figsize=(10,5))
top_customers.plot(kind="bar")

plt.title("Top 10 Customers by Spending")
plt.xlabel("Customer ID")
plt.ylabel("Total Spending")

plt.tight_layout()

# Save PNG
plt.savefig("top_customers.png")

print("top_customers.png saved")