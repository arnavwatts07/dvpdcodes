import numpy as np
data = [[35,40], [40,45], [45,50],
        [65,60], [70,75], [80,70]]
labels = ['No','No','No','Yes','Yes','Yes']
x = [60,58]
dist = []
for i in range(6):
    d = np.sqrt((data[i][0]-x[0])**2 +
                (data[i][1]-x[1])**2)
    dist.append(d)
    print("S", i+1, "Distance:", round(d,2))
nearest = np.argsort(dist)[:3]
yes = 0
no = 0
print("\nNearest Neighbours:")
for i in nearest:
    print("S", i+1, labels[i])
    if labels[i] == 'Yes':
        yes += 1
    else:
        no += 1
if yes > no:
    print("Predicted Admission: Yes")
else:
    print("Predicted Admission: No")