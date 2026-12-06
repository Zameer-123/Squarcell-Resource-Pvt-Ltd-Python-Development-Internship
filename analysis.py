import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
print(os.getcwd())
df = pd.read_csv(r"E:\Student_Data_Analysis\students.csv")
print(df.head(5))
df.info()
print(df["Math"].mean())
print(df["Science"].mean())
print(df["English"].mean())
print(df["Math"].max())
print(df["Math"].min())
print(df["Science"].max())
print(df["Science"].min())
print(df["English"].max())
print(df["English"].min())
df.plot(x="Name", y=["Math","Science","English"],kind="bar",figsize=(10,5))
plt.show()
plt.scatter(df["Math"],df["Science"])
plt.show()

sns.heatmap(df.corr(numeric_only=True),annot=True)
plt.show()