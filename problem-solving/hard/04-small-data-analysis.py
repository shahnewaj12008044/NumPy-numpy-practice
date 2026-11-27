# problem: 20 students took a test (marks out of 100).
# find the average, the pass rate (40 or more), the top 3 marks,
# and how many students scored in each grade band
import numpy as np

np.random.seed(11)
marks = np.random.randint(35, 101, 20)
print(marks)

print("average:", round(float(marks.mean()), 2))
print("passed:", (marks >= 40).sum(), "out of", len(marks))

top3 = np.sort(marks)[-3:][::-1]
print("top 3:", top3)

# grade bands: 80+, 60-79, 40-59, below 40
print("80+:", (marks >= 80).sum())
print("60-79:", ((marks >= 60) & (marks < 80)).sum())
print("40-59:", ((marks >= 40) & (marks < 60)).sum())
print("below 40:", (marks < 40).sum())


# Sample output:
# [60 98 90 48 68 59 83 67 80 39 69 47 36 72 59 52 78 99 58 62]
# average: 66.2
# passed: 18 out of 20
# top 3: [99 98 90]
# 80+: 5
# 60-79: 7
# 40-59: 6
# below 40: 2
