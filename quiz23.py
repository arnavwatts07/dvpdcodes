import numpy as np
data = [[12,3], [18,4], [22,3],
        [55,7], [62,8], [70,9]]
c1 = [12,3]
c2 = [70,9]
cluster1 = []
cluster2 = []
for i in data:
    d1 = np.sqrt((i[0]-c1[0])**2 +
                 (i[1]-c1[1])**2)
    d2 = np.sqrt((i[0]-c2[0])**2 +
                 (i[1]-c2[1])**2)
    print("Product:", i, "C1:", round(d1,2),
          "C2:", round(d2,2))
    if d1 < d2:
        cluster1.append(i)
    else:
        cluster2.append(i)
print("\nCluster 1:", cluster1)
print("Cluster 2:", cluster2)
c1 = np.mean(cluster1, axis=0)
c2 = np.mean(cluster2, axis=0)
print("\nUpdated Centroid 1:", c1)
print("Updated Centroid 2:", c2)