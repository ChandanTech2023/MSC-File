import math
import numpy as np
from scipy.optimize import linear_sum_assignment

# Typist details: Rates and Speeds
rates = [5, 6, 3, 4, 4]  # A, B, C, D, E
speeds = [12, 14, 8, 10, 11]

# Job details: Pages
jobs = ["P", "Q", "R", "S", "T"]
pages = [199, 175, 145, 298, 178]

# Calculate cost matrix (Cost = Rate * ceil(Pages / Speed))
cost_matrix = np.zeros((5, 5))
for i in range(5):
  for j in range(5):
    hours = math.ceil(pages[j] / speeds[i])
    cost_matrix[i, j] = rates[i] * hours

# Solve using Hungarian Algorithm (Linear Sum Assignment)
row_ind, col_ind = linear_sum_assignment(cost_matrix)
total_cost = cost_matrix[row_ind, col_ind].sum()

# Display Results
typist_names = ["A", "B", "C", "D", "E"]
print("=" * 50)
print("       LEAST-COST TYPIST ASSIGNMENT SOLUTION       ")
print("=" * 50)
for r, c in zip(row_ind, col_ind):
  t = typist_names[r]
  j = jobs[c]
  p = pages[c]
  hrs = math.ceil(p / speeds[r])
  cost = cost_matrix[r, c]
  print(f"Typist {t} -> Job {j} ({p} pages) | Hours: {hrs} | Cost: Rs. {cost}")
print("=" * 50)
print(f"Minimum Total Cost: Rs. {total_cost:,.2f}")
print("=" * 50)
