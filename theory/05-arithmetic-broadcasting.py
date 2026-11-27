# arithmetic and broadcasting
import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(a + b)
print(a - b)
print(a * b)
print(b / a)

# operations with a single number work on every element
print(a + 100)
print(a * 2)
print(a ** 2)

# broadcasting: a (3,) array with a (3, 1) array
m = np.array([[1], [2], [3]])
print(m + a)  # a is added to every row

# a column and a row make a table
row = np.array([1, 2, 3])
col = np.array([[10], [20]])
print(col + row)


# Sample output:
# [11 22 33 44]
# [ -9 -18 -27 -36]
# [ 10  40  90 160]
# [10. 10. 10. 10.]
# [101 102 103 104]
# [2 4 6 8]
# [ 1  4  9 16]
# [[2 3 4 5]
#  [3 4 5 6]
#  [4 5 6 7]]
# [[11 12 13]
#  [21 22 23]]
