# problem: given two arrays, find their sum, difference, product,
# and the square of each element of the first one
import numpy as np

a = np.array([4, 9, 16, 25])
b = np.array([1, 2, 3, 4])

print(a + b)
print(a - b)
print(a * b)
print(np.sqrt(a))
print(a ** 2)


# Sample output:
# [ 5 11 19 29]
# [ 3  7 13 21]
# [  4  18  48 100]
# [2. 3. 4. 5.]
# [ 16  81 256 625]
