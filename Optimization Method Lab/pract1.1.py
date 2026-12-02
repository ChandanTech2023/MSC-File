import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import linprog

# Linear Programming: Maximize Z = -150*x1 - 100*x2 + 280000
res = linprog(
    [150, 100],
    A_ub=[[1, 1], [-1, -1]],
    b_ub=[140, -120],
    bounds=[(20, 60), (70, 140)],
    method='highs',
)

x1, x2 = round(res.x[0]), round(res.x[1])
x3 = 200 - x1 - x2
print(f'Optimal Solution -> Deluxe (x1): {x1}, Standard (x2): {x2}, Economy (x3): {x3}')
print(f'Maximum Profit: Rs. {280000 - res.fun:,.2f}')

# 2. Graphical Plotting with Shaded Feasible Region
x = np.linspace(0, 80, 400)
plt.figure(figsize=(8, 6))

# Constraints
plt.axvline(20, color='r', linestyle='--', label='x1 >= 20 (Min Deluxe)')
plt.axvline(60, color='darkred', linestyle='--', label='x1 <= 60 (Max Deluxe)')
plt.axhline(70, color='b', linestyle=':', label='x2 >= 70 (Min Standard)')
plt.axhline(140, color='darkblue', linestyle=':', label='x2 <= 140 (Max Standard)')
plt.plot(x, 120 - x, color='g', label='x1 + x2 = 120 (Hotel Limit)')
plt.plot(x, 140 - x, color='purple', label='x1 + x2 = 140 (Economy Limit)')

# Shaded Feasible Region using Corner Points A(20,100), B(50,70), C(60,70), D(60,80), E(20,120)
plt.fill([20, 50, 60, 60, 20], [100, 70, 70, 80, 120], color='gray', alpha=0.35, label='Feasible Region')

# Highlight Optimal Point A (20, 100)
plt.plot(x1, x2, marker='o', markersize=8, color='red')
plt.annotate('Optimal A(20, 100)\nRs. 2,67,000', (x1, x2), xytext=(12, 5), textcoords='offset points', weight='bold', color='darkred')

plt.xlim(0, 80)
plt.ylim(50, 150)
plt.xlabel('Deluxe Packages (x1)')
plt.ylabel('Standard Packages (x2)')
plt.title('Graphical Solution - Charter Trip Optimization')
plt.legend(loc='upper right', fontsize=8)
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
