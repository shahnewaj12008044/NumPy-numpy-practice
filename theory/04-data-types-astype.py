# data types and astype
import numpy as np

a = np.array([1, 2, 3])
print(a.dtype)

b = np.array([1.5, 2.5, 3.5])
print(b.dtype)

c = np.array([1, 2, 3], dtype=float)
print(c)
print(c.dtype)

# change the type with astype
d = b.astype(int)
print(d)
print(d.dtype)

e = a.astype(str)
print(e)

# type code letters: i = int, f = float, U = unicode string
f = np.array([1, 2, 3], dtype="f")
print(f.dtype)


# Sample output:
# int64
# float64
# [1. 2. 3.]
# float64
# [1 2 3]
# int64
# ['1' '2' '3']
# float32
