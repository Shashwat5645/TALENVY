import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("retail_sales_dataset.csv")

product_sales = df.groupby("Product Category")["Total Amount"].sum()

product_sales.plot(kind="bar")

plt.title("Revenue by Product")

plt.savefig("product_revenue.png")

plt.show()