import numpy as np
from scipy.optimize import linprog

# Maximize Z = 4000*x1 + 2000*x2 + 5000*x3
c = [-4000, -2000, -5000]

# Resource constraints (A_ub * x <= b_ub)
# Labor: 12x1 + 7x2 + 9x3 <= 1260
# Wood:  22x1 + 18x2 + 16x3 <= 19008
# Screws: 2x1 + 4x2 + 3x3 <= 396
A_ub = [
    [12, 7, 9],
    [22, 18, 16],
    [2, 4, 3]
]
b_ub = [1260, 19008, 396]

# Non-negativity bounds (x1 >= 0, x2 >= 0, x3 >= 0)
bounds = [(0, None), (0, None), (0, None)]

# Run Simplex / HiGHS Solver
res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

# Display Results
x1, x2, x3 = res.x[0], res.x[1], res.x[2]
max_revenue = -res.fun

print(f"Optimal Row Boats (x1)   : {x1:.0f}")
print(f"Optimal Canoes (x2)      : {x2:.0f}")
print(f"Optimal Kayaks (x3)      : {x3:.0f}")
print(f"Maximum Total Revenue    : Rs. {max_revenue:,.2f}")

# Resource Utilization Check
labor_used = 12*x1 + 7*x2 + 9*x3
wood_used  = 22*x1 + 18*x2 + 16*x3
screws_used = 2*x1 + 4*x2 + 3*x3

print(f"\nLabor Used  : {labor_used:.0f} / 1260 hrs (Slack: {1260 - labor_used:.0f} hrs)")
print(f"Wood Used   : {wood_used:.0f} / 19008 bd ft (Slack: {19008 - wood_used:.0f} bd ft)")
print(f"Screws Used : {screws_used:.0f} / 396 kg (Slack: {396 - screws_used:.0f} kg)")
