# reshaping and resizing
import numpy as np

a = np.arange(1, 13)
print(a)

b = a.reshape(3, 4)
print(b)

print(b.reshape(2, 6))
print(b.reshape(12))

# -1 means numpy works out that size by itself
print(b.reshape(4, -1))

print(b.flatten())  # always a copy
print(b.ravel())    # a view when possible

print(b.T)  # transpose, rows become columns

c = np.array([[1, 2], [3, 4]])
print(c.reshape(4, 1))


# Sample output:
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]
# [[ 1  2  3  4  5  6]
#  [ 7  8  9 10 11 12]]
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [[ 1  2  3]
#  [ 4  5  6]
#  [ 7  8  9]
#  [10 11 12]]
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [[ 1  5  9]
#  [ 2  6 10]
#  [ 3  7 11]
#  [ 4  8 12]]
# [[1]
#  [2]
#  [3]
#  [4]]
