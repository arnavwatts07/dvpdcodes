import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("wine_clean.csv")
numeric_data = df.drop(columns=["Class"])
correlation = numeric_data.corr(method="pearson")
print("Pearson Correlation Matrix:")
print(correlation)
plt.figure(figsize=(12, 10))

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=0.5
)
plt.title("Pearson Correlation Heatmap - Wine Dataset")
plt.xlabel("Features")
plt.ylabel("Features")
plt.tight_layout()
plt.show()
pairs = []
columns = correlation.columns
for i in range(len(columns)):
    for j in range(i + 1, len(columns)):

        feature1 = columns[i]
        feature2 = columns[j]

        value = correlation.iloc[i, j]

        pairs.append(
            (feature1, feature2, value)
        )
pairs = sorted(
    pairs,
    key=lambda x: abs(x[2]),
    reverse=True
)
print("\nStrongest Correlations:")
for feature1, feature2, value in pairs[:10]:
    print(
        feature1,
        "<--->",
        feature2,
        ":",
        round(value, 4)
    )