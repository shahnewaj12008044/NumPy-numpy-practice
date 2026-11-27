# problem: from the temperatures below, keep only the hot days
# (above 30), count them, and replace the cold days (below 25) with 25
import numpy as np

temp = np.array([28, 33, 21, 35, 30, 24, 38, 27, 31, 22])

hot = temp[temp > 30]
print(hot)
print(len(hot))

print(np.where(temp < 25, 25, temp))

# days that are between 25 and 32
print(temp[(temp >= 25) & (temp <= 32)])


# Sample output:
# [33 35 38 31]
# 4
# [28 33 25 35 30 25 38 27 31 25]
# [28 30 27 31]
