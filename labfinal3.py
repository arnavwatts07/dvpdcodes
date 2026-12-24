import pandas as pd
import math

# Q1: Create DataFrame
data = {
    'Study Hours': [2, 3, 4, 5, 6, 7, 8, 2, 5, 3],
    'Attendance': [55, 60, 65, 70, 75, 80, 85, 50, 72, 58],
    'Previous Marks': [40, 45, 50, 55, 60, 65, 70, 35, 58, 42],
    'Result': ['Fail', 'Fail', 'Fail', 'Pass', 'Pass',
               'Pass', 'Pass', 'Fail', 'Pass', 'Fail']
}

df = pd.DataFrame(data)

print(df)
print("\nFirst Five Records:")
print(df.head())

print("\nRows and Columns:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

X = df[['Study Hours', 'Attendance', 'Previous Marks']].values
y = df['Result'].values

def euclidean_distance(a, b):
    distance = 0
    for i in range(len(a)):
        distance += (a[i] - b[i]) ** 2
    return math.sqrt(distance)

def knn_predict(X, y, new_student, k):
    distances = []

    for i in range(len(X)):
        d = euclidean_distance(X[i], new_student)
        distances.append((d, y[i]))

    distances.sort(key=lambda x: x[0])

    neighbors = distances[:k]

    pass_count = 0
    fail_count = 0

    for d, label in neighbors:
        if label == 'Pass':
            pass_count += 1
        else:
            fail_count += 1

    if pass_count > fail_count:
        return 'Pass'
    else:
        return 'Fail'

# Train/test prediction
new_student = [4, 68, 52]

prediction = knn_predict(X, y, new_student, 3)

print("\nPredicted Result:", prediction)