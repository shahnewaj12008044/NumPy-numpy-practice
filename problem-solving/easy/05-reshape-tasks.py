# problem: turn the numbers 1 to 12 into a 3x4 table,
# then into a 4x3 table, then back into a flat list
import numpy as np

a = np.arange(1, 13)
print(a.reshape(3, 4))
print(a.reshape(4, 3))
print(a.reshape(3, 4).flatten())

# one row per subject, 4 students: find each student's total
scores = np.array([[70, 80, 90, 60], [65, 75, 85, 95], [88, 92, 78, 84]])
print(scores.sum(axis=1))


# Sample output:
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]
# [[ 1  2  3]
#  [ 4  5  6]
#  [ 7  8  9]
#  [10 11 12]]
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [300 320 342]
