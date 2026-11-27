# problem: create these arrays
# a) numbers 0 to 9, b) five 3.5s, c) a 3x3 of zeros, d) even numbers from 2 to 20
import numpy as np

a = np.arange(10)
print(a)

b = np.full(5, 3.5)
print(b)

c = np.zeros((3, 3), dtype=int)
print(c)

d = np.arange(2, 21, 2)
print(d)


# Sample output:
# [0 1 2 3 4 5 6 7 8 9]
# [3.5 3.5 3.5 3.5 3.5]
# [[0 0 0]
#  [0 0 0]
#  [0 0 0]]
# [ 2  4  6  8 10 12 14 16 18 20]
