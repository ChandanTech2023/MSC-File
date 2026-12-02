import numpy as np
def display_kkt_conditions():
    print("\n--- Step 1: Kuhn-Tucker (KKT) Conditions Setup ---")
    print("Objective Function : Minimize z = x1^2 + x2^2")
    print("Constraints (<= 0) : g1 = 4 - x1 - x2 <= 0")
    print("                     g2 = 5 - 2x1 - x2 <= 0")
    print("\nLagrangian Function:")
    print("  L = x1^2 + x2^2 + lam1*(4 - x1 - x2) + lam2*(5 - 2x1 - x2)")
    print("\nKuhn-Tucker Conditions:")
    print("  (a) 2*x1 - lam1 - 2*lam2 = 0")
    print("      2*x2 - lam1 -   lam2 = 0")
    print("  (b) lam1*(4 - x1 - x2) = 0  and  lam2*(5 - 2x1 - x2) = 0")
    print("  (c) x1 + x2 >= 4,  2*x1 + x2 >= 5,  x1, x2 >= 0")
    print("  (d) lam1 >= 0,  lam2 >= 0")
def solve_kkt_cases():
    print("\n--- Step 2: Testing All Four KKT Multiplier Cases ---")

    cases = [
        ("Case 1: lam1 = 0, lam2 = 0 (Both Inactive)", "none"),
        ("Case 2: lam1 > 0, lam2 = 0 (Only g1 Active)", "g1"),
        ("Case 3: lam1 = 0, lam2 > 0 (Only g2 Active)", "g2"),
        ("Case 4: lam1 > 0, lam2 > 0 (Both Active)", "both"),
    ]
    valid_solutions = []

    for title, mode in cases:
        print(f"\n{title}")
        if mode == "none":
            x1, x2, lam1, lam2 = 0.0, 0.0, 0.0, 0.0
        elif mode == "g1":
            # 2x1 = lam1, 2x2 = lam1 => x1 = x2; x1 + x2 = 4 => x1 = 2, x2 = 2
            x1, x2 = 2.0, 2.0
            lam1, lam2 = 2 * x1, 0.0
        elif mode == "g2":
            # 2x1 = 2*lam2, 2x2 = lam2 => x1 = 2*x2; 2x1 + x2 = 5 => x2 = 1, x1 = 2
            x1, x2 = 2.0, 1.0
            lam1, lam2 = 0.0, 2 * x2
        elif mode == "both":
            # Solve x1 + x2 = 4 and 2x1 + x2 = 5
            A = np.array([[1, 1], [2, 1]], dtype=float)
            b = np.array([4, 5], dtype=float)
            x1, x2 = np.linalg.solve(A, b)
            # Solve lam1 + 2*lam2 = 2*x1 and lam1 + lam2 = 2*x2
            L_mat = np.array([[1, 2], [1, 1]], dtype=float)
            L_rhs = np.array([2 * x1, 2 * x2], dtype=float)
            lam1, lam2 = np.linalg.solve(L_mat, L_rhs)

        # Check primal feasibility (c) and dual feasibility (d)
        c1_ok = (x1 + x2) >= 4 - 1e-9
        c2_ok = (2 * x1 + x2) >= 5 - 1e-9
        non_neg = (x1 >= -1e-9) and (x2 >= -1e-9)
        dual_ok = (lam1 >= -1e-9) and (lam2 >= -1e-9)

        print(f"  Solution   : x1 = {x1:.2f}, x2 = {x2:.2f}")
        print(f"  Multipliers: lam1 = {lam1:.2f}, lam2 = {lam2:.2f}")

        if c1_ok and c2_ok and non_neg and dual_ok:
            z_val = x1**2 + x2**2
            print(f"  Status     : FEASIBLE & OPTIMAL! Minimum z = {z_val:.2f}")
            valid_solutions.append((z_val, x1, x2, lam1, lam2))
        else:
            reasons = []
            if not c1_ok:
                reasons.append("Violates x1 + x2 >= 4")
            if not c2_ok:
                reasons.append("Violates 2x1 + x2 >= 5")
            if not dual_ok:
                reasons.append("Negative Lagrange multiplier (lam < 0)")
            print(f"  Status     : REJECTED ({', '.join(reasons)})")

    if valid_solutions:
        best_z, bx1, bx2, bl1, bl2 = min(valid_solutions)
        print("\n================ FINAL OPTIMAL SOLUTION ================")
        print(f"Optimal Point (x1, x2) : ({bx1:.2f}, {bx2:.2f})")
        print(f"Multipliers (lam1,lam2): ({bl1:.2f}, {bl2:.2f})")
        print(f"Minimum Value (z)      : {best_z:.2f}")
        print("========================================================")

def main():
    while True:
        print("\n=====================================================")
        print("   KUHN-TUCKER NLPP SOLVER (PRACTICAL 4.2)           ")
        print("=====================================================")
        print("1. Display Kuhn-Tucker (KKT) Conditions")
        print("2. Evaluate All Cases & Find Optimal Minimum")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            display_kkt_conditions()
        elif choice == "2":
            solve_kkt_cases()
        elif choice == "3":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
