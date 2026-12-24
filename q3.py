import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MaxAbsScaler
df = pd.read_csv("wine_clean.csv")
print("Dataset:")
print(df.head())
print("\nShape of dataset:")
print(df.shape)
print("\nColumns:")
print(df.columns)
numeric_data = df.drop(columns=["Class"])
print("\nNumerical Features:")
print(numeric_data.head())
minmax_scaler = MinMaxScaler()
minmax_data = pd.DataFrame(
    minmax_scaler.fit_transform(numeric_data),
    columns=numeric_data.columns
)
zscore_scaler = StandardScaler()
zscore_data = pd.DataFrame(
    zscore_scaler.fit_transform(numeric_data),
    columns=numeric_data.columns
)
maxabs_scaler = MaxAbsScaler()
maxabs_data = pd.DataFrame(
    maxabs_scaler.fit_transform(numeric_data),
    columns=numeric_data.columns
)
print("\nMin-Max:")
print(minmax_data.head())
print("\nZ-Score:")
print(zscore_data.head())
print("\nMax-Abs:")
print(maxabs_data.head())

feature = "Alcohol"
plt.figure(figsize=(8, 5))
plt.hist(numeric_data[feature], bins=10)
plt.xlabel(feature)
plt.ylabel("Frequency")
plt.title("Original " + feature)
plt.show()
plt.figure(figsize=(8, 5))
plt.hist(minmax_data[feature], bins=10)
plt.xlabel(feature)
plt.ylabel("Frequency")
plt.title("Min-Max Normalized " + feature)
plt.show()
plt.figure(figsize=(8, 5))
plt.hist(zscore_data[feature], bins=10)
plt.xlabel(feature)
plt.ylabel("Frequency")
plt.title("Z-Score Normalized " + feature)
plt.show()
plt.figure(figsize=(8, 5))
plt.hist(maxabs_data[feature], bins=10)
plt.xlabel(feature)
plt.ylabel("Frequency")
plt.title("Max-Abs Normalized " + feature)
plt.show()