import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("retail_sales_dataset.csv")

gender_sales = df.groupby("Gender")["Total Amount"].sum()

gender_sales.plot(kind="pie", autopct="%1.1f%%")

plt.ylabel("")

plt.title("Revenue by Gender")

plt.savefig("gender_sales.png")

plt.show()