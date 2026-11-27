# problem: a shop sells 3 items. prices are [20, 35, 50] taka.
# two customers buy [2, 1, 3] and [1, 4, 2] items.
# find what each customer pays, using matrix multiplication
import numpy as np

prices = np.array([20, 35, 50])
bought = np.array([[2, 1, 3], [1, 4, 2]])

print(bought @ prices)

# total items of each type sold
print(bought.sum(axis=0))

# the same with dot
print(np.dot(bought, prices))


# Sample output:
# [225 260]
# [3 5 5]
# [225 260]
