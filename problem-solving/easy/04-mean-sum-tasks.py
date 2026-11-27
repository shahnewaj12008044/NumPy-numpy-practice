# problem: for the marks below, find the total, the average,
# the highest mark and the lowest mark
import numpy as np

marks = np.array([72, 85, 90, 68, 77, 95, 81])

print(marks.sum())
print(marks.mean())
print(marks.max())
print(marks.min())

# how many students scored above 80?
print((marks > 80).sum())


# Sample output:
# 568
# 81.14285714285714
# 95
# 68
# 4
