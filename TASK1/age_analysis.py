import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("retail_sales_dataset.csv")

bins = [0,20,30,40,100]
labels = ["Teen","20-29","30-39","40+"]

df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels)

age_sales = df.groupby("Age Group")["Total Amount"].sum()

age_sales.plot(kind="bar")

plt.title("Sales by Age Group")

plt.savefig("age_sales.png")

plt.show()