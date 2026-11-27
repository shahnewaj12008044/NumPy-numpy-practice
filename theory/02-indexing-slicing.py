# indexing and slicing
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[0])    # first element
print(a[-1])   # last element
print(a[1:4])  # from index 1 to 3
print(a[:3])   # first three
print(a[::2])  # every second element

m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(m[0, 1])   # row 0, column 1
print(m[1])      # whole row 1
print(m[:, 2])   # whole column 2
print(m[0:2, 1:3])

# change one element
m[0, 0] = 99
print(m)


# Sample output:
# 10
# 50
# [20 30 40]
# [10 20 30]
# [10 30 50]
# 2
# [4 5 6]
# [3 6 9]
# [[2 3]
#  [5 6]]
# [[99  2  3]
#  [ 4  5  6]
#  [ 7  8  9]]
