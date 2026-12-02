import numpy as np
from scipy.optimize import linprog

# rate matrix (Rows: Years 1-4, Cols: Investments A, B, C, D, E)
returns = np.array([
    [0.80, 0.90, 0.60, 0.75, 1.00],  # Year 1
    [0.55, 0.65, 0.40, 0.60, 0.50],  # Year 2
    [0.30, 0.25, 0.30, 0.50, 0.20],  # Year 3
    [0.15, 0.12, 0.25, 0.35, 0.10],  # Year 4
])

# Objective: Maximize total return -> Minimize negative return in linprog
c = -returns.flatten()

# Constraints setup (A_ub * x <= b_ub)
A_ub, b_ub = [], []

# Capital available per year (Supply constraints)
capital = [500, 600, 750, 800]
for i in range(4):
  row = np.zeros((4, 5))
  row[i, :] = 1
  A_ub.append(row.flatten())
  b_ub.append(capital[i])

# Maximum investment per type (Demand constraints)
max_inv = [750, 600, 500, 800, 750]
for j in range(5):
  row = np.zeros((4, 5))
  row[:, j] = 1
  A_ub.append(row.flatten())
  b_ub.append(max_inv[j])

# Bounds (non-negative investments)
bounds = [(0, None)] * 20

# Solve Linear Program / Transportation Problem
res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")

# Display Results
allocation = res.x.reshape((4, 5))
inv_names = ["A", "B", "C", "D", "E"]
max_total_return = -res.fun

print("=" * 55)
print("       OPTIMAL INVESTMENT ALLOCATION STRATEGY       ")
print("=" * 55)
for i in range(4):
  for j in range(5):
    if allocation[i, j] > 1e-5:
      print(
          f"Year {i+1} Capital -> Invest Rs. {allocation[i, j]:,.1f}k into"
          f" Option {inv_names[j]}"
      )

print("=" * 55)
print(f"Maximum Total Net Return: Rs. {max_total_return:,.2f} thousand")
print("=" * 55)
