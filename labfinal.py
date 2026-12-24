import pandas as pd 
import math
data = {
    'Study Hours': [2, 3, 4, 5, 6, 7, 8, 2, 5, 3],
    'Attendance': [55, 60, 65, 70, 75, 80, 85, 50, 72, 58],
    'Previous Marks': [40, 45, 50, 55, 60, 65, 70, 35, 58, 42],
    'Result': ['Fail', 'Fail', 'Fail', 'Pass', 'Pass',
               'Pass', 'Pass', 'Fail', 'Pass', 'Fail']
}

df = pd.DataFrame(data)
print(df)

print("\n First Five Records:")
print(df.head())

print("\n Rows and columns:",df.shape)
print("\n Missing values:")
print(df.isnull().sum())
X = df[['Study Hours', 'Attendance', 'Previous Marks']].values
y = df['Result'].values

def euclidean_distance(a, b):
    distance=0
    