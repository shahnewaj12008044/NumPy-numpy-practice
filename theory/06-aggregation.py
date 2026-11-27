# aggregation: sum, mean, min, max
import numpy as np

a = np.array([3, 1, 4, 1, 5, 9])
print(a.sum())
print(a.mean())
print(a.min())
print(a.max())
print(a.std())

m = np.array([[1, 2, 3], [4, 5, 6]])
print(m.sum())
print(m.sum(axis=0))  # sum down each column
print(m.sum(axis=1))  # sum across each row
print(m.mean(axis=1))

print(np.cumsum(a))  # running total


# Sample output:
# 23
# 3.8333333333333335
# 1
# 9
# 2.733536577809454
# 21
# [5 7 9]
# [ 6 15]
# [2. 5.]
# [ 3  4  8  9 14 23]
