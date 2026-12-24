import pandas as pd
import math

data = {
    'Study Hours': [2,3,4,5,6,7,8,2,5,3],
    'Attendance': [55,60,65,70,75,80,85,50,72,58],
    'Previous Marks': [40,45,50,55,60,65,70,35,58,42],
    'Result': ['Fail','Fail','Fail','Pass','Pass','Pass','Pass','Fail','Pass','Fail']
}

df = pd.DataFrame(data)

print(df)
print(df.head())
print(df.shape)
print(df.isnull().sum())

X = df.iloc[:, 0:3].values
y = df.iloc[:, 3].values

new = [4, 68, 52]

dist = []

for i in range(len(X)):
    d = math.sqrt(sum((X[i][j] - new[j])**2 for j in range(3)))
    dist.append((d, y[i]))

dist.sort()

k = 3
p = 0
f = 0

for i in range(k):
    if dist[i][1] == 'Pass':
        p += 1
    else:
        f += 1

if p > f:
    print("Predicted Result: Pass")
else:
    print("Predicted Result: Fail")