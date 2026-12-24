import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#1
df = pd.read_csv("factory_machine.csv")
print("First 6 rows:")
print(df.head(6))
print("\nShape of dataset:")
print(df.shape)
print("\nNumber of records:", df.shape[0])
print("Number of columns:", df.shape[1])
print("\nData types:")
print(df.dtypes)

#2
print("Missing values before cleaning:")
print(df.isnull().sum())
df["Units_Produced"] = df["Units_Produced"].fillna(
    df["Units_Produced"].median()
)
df["Energy_kWh"] = df["Energy_kWh"].fillna(
    df["Energy_kWh"].median()
)
print("\nMissing values after cleaning:")
print(df.isnull().sum())
print("\nUpdated records:")
print(df[df["Date"] == "2026-09-15"])

#3
minimum = df["Units_Produced"].min()
maximum = df["Units_Produced"].max()
df["Units_Scaled"] = (
    (df["Units_Produced"] - minimum) /
    (maximum - minimum)
)
print("First 5 scaled values:")
print(df["Units_Scaled"].head(5))
print("\nMinimum:", df["Units_Scaled"].min())
print("Maximum:", df["Units_Scaled"].max())

mean_energy = df["Energy_kWh"].mean()
std_energy = df["Energy_kWh"].std()
df["Energy_ZScore"] = (
    (df["Energy_kWh"] - mean_energy) / std_energy
)
#4
print("First 5 Z-scores:")
print(df["Energy_ZScore"].head(5))
outliers = df[df["Energy_ZScore"].abs() > 2]

print("\nRecords with absolute Z-score > 2:")
print(outliers[["Date", "Machine_ID", "Energy_kWh", "Energy_ZScore"]])


#5
daily_production = df.groupby("Date")["Units_Produced"].sum()
print("Daily production:")
print(daily_production)
plt.figure(figsize=(10, 5))

plt.plot(
    daily_production.index,
    daily_production.values,
    marker="o",
    linestyle="-"
)
plt.title("Daily Production Trend")
plt.xlabel("Date")
plt.ylabel("Total Units Produced")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()
highest_date = daily_production.idxmax()
highest_production = daily_production.max()
print("Date with highest production:", highest_date)
print("Highest production:", highest_production)


#6
plt.figure(figsize=(8, 5))

df.boxplot(
    column="Downtime_Min",
    by="Machine_ID"
)

plt.title("Downtime Distribution by Machine")
plt.suptitle("")
plt.xlabel("Machine ID")
plt.ylabel("Downtime (Minutes)")
plt.tight_layout()
plt.show()


#7
plt.figure(figsize=(8, 5))
plt.scatter(
    df["Units_Produced"],
    df["Energy_kWh"]
)
plt.title("Production vs Energy Consumption")
plt.xlabel("Units Produced")
plt.ylabel("Energy Consumption (kWh)")
plt.grid(True)
plt.tight_layout()
plt.show()
correlation = df["Units_Produced"].corr(df["Energy_kWh"])
print("Correlation coefficient:", correlation)