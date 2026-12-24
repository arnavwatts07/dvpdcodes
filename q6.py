import pandas as pd
df = pd.read_csv("wine_clean.csv")
data = df["Alcohol"]
equal_width = pd.cut(data, bins=10)
equal_frequency = pd.qcut(
    data,
    q=5,
    duplicates="drop"
)
print("Equal-Width Binning:")
print(equal_width.value_counts().sort_index())
print("\nEqual-Frequency Binning:")
print(equal_frequency.value_counts().sort_index())