# problem: three points on a line are at x = 0, 3 and 7.
# find the distance between every pair of points, without any loop.
# hint: subtract a column from a row
import numpy as np

x = np.array([0, 3, 7])

# x[:, None] is a column, x is a row: the result is a 3x3 table
diff = x[:, None] - x
print(diff)

dist = np.abs(diff)
print(dist)

# the same idea: a multiplication table from 1 to 5
n = np.arange(1, 6)
print(n[:, None] * n)


# Sample output:
# [[ 0 -3 -7]
#  [ 3  0 -4]
#  [ 7  4  0]]
# [[0 3 7]
#  [3 0 4]
#  [7 4 0]]
# [[ 1  2  3  4  5]
#  [ 2  4  6  8 10]
#  [ 3  6  9 12 15]
#  [ 4  8 12 16 20]
#  [ 5 10 15 20 25]]
