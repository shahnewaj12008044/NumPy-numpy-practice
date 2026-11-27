# problem: roll a die 1000 times and count how many times each face came up.
# then flip a coin 100 times and count the heads
import numpy as np

np.random.seed(7)

rolls = np.random.randint(1, 7, 1000)
for face in range(1, 7):
    print(face, (rolls == face).sum())

flips = np.random.randint(0, 2, 100)  # 0 = tails, 1 = heads
print("heads:", (flips == 1).sum())
print("tails:", (flips == 0).sum())


# Sample output:
# 1 182
# 2 166
# 3 167
# 4 156
# 5 169
# 6 160
# heads: 46
# tails: 54
