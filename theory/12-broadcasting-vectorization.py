# broadcasting and vectorization
import numpy as np

# a (4,) row added to every row of a (3, 4) matrix
m = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(m + np.array([10, 20, 30, 40]))

# a (3, 1) column added to every column
print(m + np.array([[100], [200], [300]]))

# vectorized: one line, no loop
a = np.arange(1, 6)
print(a * a)
print(np.sqrt(a))
print(a > 3)

# same job with a loop, for comparison
squares = []
for x in a:
    squares.append(x * x)
print(squares)

# big array: vectorized sum of squares, no loop at all
big = np.arange(1, 100001)
print((big ** 2).sum())


# Sample output:
# [[11 22 33 44]
#  [15 26 37 48]
#  [19 30 41 52]]
# [[101 102 103 104]
#  [205 206 207 208]
#  [309 310 311 312]]
# [ 1  4  9 16 25]
# [1.         1.41421356 1.73205081 2.         2.23606798]
# [False False False  True  True]
# [1, 4, 9, 16, 25]
# 333338333350000
