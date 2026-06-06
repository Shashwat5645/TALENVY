import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Sum quantity sold by product category
quantity = df.groupby("Product Category")["Quantity"].sum()

# Create chart
plt.figure(figsize=(8,5))
quantity.plot(kind="bar")

plt.title("Quantity Sold by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Quantity Sold")

plt.tight_layout()

# Save PNG
plt.savefig("quantity_sold.png")

print("quantity_sold.png saved")