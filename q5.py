import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("wine_clean.csv")
data = df["Alcohol"]
equal_frequency = pd.qcut(
    data,
    q=5,
    duplicates="drop"
)
print("Equal-Frequency Binning - 5 Bins")
print(equal_frequency.value_counts().sort_index())
plt.figure(figsize=(8, 5))
plt.hist(data, bins=10)
plt.xlabel("Alcohol")
plt.ylabel("Frequency")
plt.title("Original Alcohol Distribution")
plt.show()
plt.figure(figsize=(8, 5))

plt.hist(
    data,
    bins=equal_frequency.cat.categories.left.tolist()
    + [equal_frequency.cat.categories.right[-1]]
)
plt.xlabel("Alcohol")
plt.ylabel("Frequency")
plt.title("Equal-Frequency Binning - 5 Bins")
plt.show()