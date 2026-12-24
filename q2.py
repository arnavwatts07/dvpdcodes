import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("student_performance.csv")
numeric_data = df.select_dtypes(include=['number'])
correlation = numeric_data.corr(method='pearson')
print("Pearson Correlation Matrix:")
print(correlation)
plt.figure(figsize=(12, 9))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Pearson Correlation Heatmap")
plt.xlabel("Features")
plt.ylabel("Features")
plt.tight_layout()
plt.show()
if "FinalGrade" in correlation.columns:
    finalgrade_corr = correlation["FinalGrade"].sort_values(
        ascending=False
    )
    print("\nCorrelation with FinalGrade:")
    print(finalgrade_corr)
    plt.figure(figsize=(10, 6))

    finalgrade_corr.drop("FinalGrade").sort_values().plot(
        kind="barh"
    )
    plt.xlabel("Pearson Correlation")
    plt.ylabel("Feature")
    plt.title("Feature Correlation with FinalGrade")
    plt.tight_layout()
    plt.show()