import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
data = {
    'Study Hours': [2, 3, 4, 5, 6, 7, 8, 2, 5, 3],
    'Attendance': [55, 60, 65, 70, 75, 80, 85, 50, 72, 58],
    'Previous Marks': [40, 45, 50, 55, 60, 65, 70, 35, 58, 42],
    'Result': ['Fail', 'Fail', 'Fail', 'Pass', 'Pass',
               'Pass', 'Pass', 'Fail', 'Pass', 'Fail']
}

df = pd.DataFrame(data)

# Display DataFrame
print("Dataset:")
print(df)

# Display first five records
print("\nFirst Five Records:")
print(df.head())

# Number of rows and columns
print("\nShape:", df.shape)

# Q2: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Separate independent and dependent variables
X = df[['Study Hours', 'Attendance', 'Previous Marks']]
y = df['Result']

# Convert Result into numerical values
y = y.map({'Fail': 0, 'Pass': 1})

# Q3: Implement KNN
knn = KNeighborsClassifier(n_neighbors=3)

# Train model
knn.fit(X, y)

# New student's data
new_student = pd.DataFrame(
    [[4, 68, 52]],
    columns=['Study Hours', 'Attendance', 'Previous Marks']
)

# Predict result
prediction = knn.predict(new_student)

# Display predicted class
if prediction[0] == 1:
    print("\nPredicted Result: Pass")
else:
    print("\nPredicted Result: Fail")