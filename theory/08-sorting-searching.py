# sorting and searching
import numpy as np

a = np.array([5, 2, 9, 1, 7])
print(np.sort(a))
print(np.sort(a)[::-1])  # largest first

print(np.argsort(a))  # positions that would sort it

m = np.array([[3, 1], [2, 4]])
print(np.sort(m, axis=0))
print(np.sort(m, axis=1))

print(np.argmax(a))  # position of the largest
print(np.argmin(a))  # position of the smallest

s = np.array([1, 3, 5, 7, 9])
print(np.searchsorted(s, 6))  # where 6 would go to keep it sorted
print(np.searchsorted(s, 5))


# Sample output:
# [1 2 5 7 9]
# [9 7 5 2 1]
# [3 1 0 4 2]
# [[2 1]
#  [3 4]]
# [[1 3]
#  [2 4]]
# 2
# 3
# 3
# 2
