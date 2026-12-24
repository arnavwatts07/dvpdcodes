import numpy as np
data = [[35,40], [40,45], [45,50],
        [65,60], [70,75], [80,70]]
labels = ['No','No','No','Yes','Yes','Yes']
x = [55,65]
dist = []
for i in range(6):
    d = np.sqrt((data[i][0]-x[0])**2 +
                (data[i][1]-x[1])**2)
    dist.append(d)
nearest = np.argsort(dist)[:3]
yes = 0
no = 0
for i in nearest:
    w = 1/dist[i]
    print("S", i+1, "Distance:", round(dist[i],2),
          "Weight:", round(w,5))
    if labels[i] == 'Yes':
        yes += w
    else:
        no += w
print("\nYes Weight:", round(yes,5))
print("No Weight:", round(no,5))
if yes > no:
    print("Predicted Admission: Yes")
else:
    print("Predicted Admission: No")