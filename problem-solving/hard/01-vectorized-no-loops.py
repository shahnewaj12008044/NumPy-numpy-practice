# problem: the loop below squares every number and adds 1.
# rewrite it with numpy, no loop at all, and check both give the same answer
import numpy as np

a = np.array([2, 5, 8, 11, 14])

# the slow way, with a loop
out_loop = []
for x in a:
    out_loop.append(x * x + 1)
print(out_loop)

# the numpy way, no loop
out_np = a * a + 1
print(out_np)

print(np.array_equal(np.array(out_loop), out_np))

# same trick on a 2d array: add 10 to every element over 50
m = np.array([[40, 60], [55, 30]])
print(np.where(m > 50, m + 10, m))


# Sample output:
# [5, 26, 65, 122, 197]
# [  5  26  65 122 197]
# True
# [[40 70]
#  [65 30]]
