# problem: save 10 daily temperatures to a file, load it back,
# and find the average, the hottest day and the coldest day
import numpy as np

temp = np.array([29, 31, 28, 33, 30, 27, 32, 34, 26, 30])
np.savetxt("temps.txt", temp, fmt="%d")

data = np.loadtxt("temps.txt", dtype=int)
print(data)
print("average:", data.mean())
print("hottest:", data.max(), "on day", np.argmax(data) + 1)
print("coldest:", data.min(), "on day", np.argmin(data) + 1)


# Sample output:
# [29 31 28 33 30 27 32 34 26 30]
# average: 30.0
# hottest: 34 on day 8
# coldest: 26 on day 9
