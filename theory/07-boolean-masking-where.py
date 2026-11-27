# boolean masking and where
import numpy as np

a = np.array([3, 7, 2, 9, 4, 8])
print(a > 5)  # a mask: True where the condition holds

print(a[a > 5])  # only the elements that pass

mask = (a % 2 == 0)
print(a[mask])

# np.where picks one value or the other
print(np.where(a > 5, "big", "small"))

# replace values with where
print(np.where(a < 5, 0, a))

# combine two conditions
print(a[(a > 3) & (a < 9)])


# Sample output:
# [False  True False  True False  True]
# [7 9 8]
# [2 4 8]
# ['small' 'big' 'small' 'big' 'small' 'big']
# [0 7 0 9 0 8]
# [7 4 8]
