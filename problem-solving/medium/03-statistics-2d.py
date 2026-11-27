# problem: marks of 4 students in 3 subjects (rows = students)
# find each student's average, each subject's average,
# and the best student overall
import numpy as np

marks = np.array([[78, 85, 90], [66, 74, 80], [92, 88, 95], [70, 65, 72]])

print(marks.mean(axis=1))  # each student
print(marks.mean(axis=0))  # each subject
print(marks.max(axis=1))   # best subject per student

best = np.argmax(marks.mean(axis=1))
print(best, "scored the highest average")
print(marks[best])


# Sample output:
# [84.33333333 73.33333333 91.66666667 69.        ]
# [76.5  78.   84.25]
# [90 80 95 72]
# 2 scored the highest average
# [92 88 95]
