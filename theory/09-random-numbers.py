# random numbers
import numpy as np

np.random.seed(42)  # same numbers every time you run it

print(np.random.rand(3))           # 3 numbers between 0 and 1
print(np.random.randint(1, 7, 5))  # 5 dice rolls, 1 to 6
print(np.random.choice([10, 20, 30]))  # pick one at random
print(np.random.randn(2, 3))       # from the normal distribution

a = np.array([1, 2, 3, 4, 5])
np.random.shuffle(a)  # shuffles in place
print(a)

print(np.random.randint(0, 100, (2, 3)))


# Sample output:
# [0.37454012 0.95071431 0.73199394]
# [5 5 2 3 3]
# 30
# [[ 0.27904129  1.01051528 -0.58087813]
#  [-0.52516981 -0.57138017 -0.92408284]]
# [2 3 1 4 5]
# [[90 58 41]
#  [91 59 79]]
