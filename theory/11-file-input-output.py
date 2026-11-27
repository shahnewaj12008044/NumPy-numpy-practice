# file input and output
import numpy as np

marks = np.array([78, 85, 90, 66, 88])

# save as plain text, one number per line
np.savetxt("marks.txt", marks, fmt="%d")
print("saved marks.txt")

loaded = np.loadtxt("marks.txt", dtype=int)
print(loaded)
print(loaded.mean())

# save as .npy, keeps the shape and type
m = np.array([[1, 2], [3, 4]])
np.save("matrix.npy", m)
print(np.load("matrix.npy"))

# save two arrays in one .npz file
np.savez("two_arrays.npz", a=marks, b=m)
data = np.load("two_arrays.npz")
print(data["a"])
print(data["b"])


# Sample output:
# saved marks.txt
# [78 85 90 66 88]
# 81.4
# [[1 2]
#  [3 4]]
# [78 85 90 66 88]
# [[1 2]
#  [3 4]]
