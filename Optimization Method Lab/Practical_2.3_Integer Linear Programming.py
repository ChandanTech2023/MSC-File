from fractions import Fraction
import math


def display_formulation():
    print("\n--- Part (a): LPP Mathematical Formulation ---")
    print("Let x1 = Number of Zee-shirts")
    print("Let x2 = Number of Button-down shirts")
    print("\nMaximize Profit Z = 1*x1 + 4*x2")
    print("Subject to:")
    print("  2*x1 + 4*x2 <= 7   (Tailor A max hours)")
    print("  5*x1 + 3*x2 <= 15  (Tailor B max hours)")
    print("  x1, x2 >= 0 and integers")


def print_tableau(tableau, basis, headers):
    print("\n" + "-" * 58)
    print(f"{'Basis':<7} | " + " | ".join(f"{h:<7}" for h in headers))
    print("-" * 58)
    for i, b in enumerate(basis):
        row_str = " | ".join(f"{str(val):<7}" for val in tableau[i])
        print(f"{b:<7} | {row_str}")
    zj_cj = " | ".join(f"{str(val):<7}" for val in tableau[-1])
    print("-" * 58)
    print(f"{'Zj-Cj':<7} | {zj_cj}")
    print("-" * 58)


def solve_gomory_ilpp():
    # Standard Simplex Tableau with fractions for exact arithmetic
    # Columns: x1, x2, s1, s2, RHS
    headers = ["x1", "x2", "s1", "s2", "RHS"]
    basis = ["s1", "s2"]
    tableau = [
        [Fraction(2), Fraction(4), Fraction(1), Fraction(0), Fraction(7)],
        [Fraction(5), Fraction(3), Fraction(0), Fraction(1), Fraction(15)],
        [Fraction(-1), Fraction(-4), Fraction(0), Fraction(0), Fraction(0)],
    ]

    print("\n[Step 1] Solving Continuous LPP using Simplex Method...")
    # Standard Simplex Loop
    while any(val < 0 for val in tableau[-1][:-1]):
        # Entering variable (most negative Zj-Cj)
        pivot_col = min(
            range(len(headers) - 1), key=lambda j: tableau[-1][j]
        )
        # Leaving variable (minimum positive ratio)
        ratios = []
        for i in range(len(basis)):
            if tableau[i][pivot_col] > 0:
                ratios.append((tableau[i][-1] / tableau[i][pivot_col], i))
        _, pivot_row = min(ratios)

        # Pivot operation
        basis[pivot_row] = headers[pivot_col]
        pivot_val = tableau[pivot_row][pivot_col]
        tableau[pivot_row] = [x / pivot_val for x in tableau[pivot_row]]
        for i in range(len(tableau)):
            if i != pivot_row:
                factor = tableau[i][pivot_col]
                tableau[i] = [
                    tableau[i][j] - factor * tableau[pivot_row][j]
                    for j in range(len(headers))
                ]

    print_tableau(tableau, basis, headers)
    x1_val = tableau[basis.index("x1")][-1] if "x1" in basis else Fraction(0)
    x2_val = tableau[basis.index("x2")][-1] if "x2" in basis else Fraction(0)
    print(
        f"Continuous Optimal Solution: x1 = {x1_val}, x2 = {x2_val} ({float(x2_val)}), Max Profit Z = Rs. {tableau[-1][-1]}"
    )

    # Step 2: Check for non-integer values and apply Gomory Cut
    print("\n[Step 2] Part (b): Applying Gomory's Cutting Plane Method...")
    cut_count = 1
    while True:
        # Find row with largest fractional part in RHS
        max_frac = Fraction(0)
        cut_row_idx = -1
        for i in range(len(basis)):
            rhs = tableau[i][-1]
            frac = rhs - math.floor(rhs)
            if frac > max_frac:
                max_frac = frac
                cut_row_idx = i

        if max_frac == 0:
            break  # All basic variables are integers!

        print(
            f"\n--> Generating Gomory Cut #{cut_count} from row '{basis[cut_row_idx]}' (RHS = {tableau[cut_row_idx][-1]}):"
        )
        # Add new slack column 'g1' before RHS
        cut_name = f"g{cut_count}"
        headers.insert(-1, cut_name)
        for row in tableau:
            row.insert(-1, Fraction(0))

        # Build Gomory cut row: -f_ij for non-basic vars, 1 for g_k, -f_0 for RHS
        new_row = []
        for j in range(len(headers) - 2):
            val = tableau[cut_row_idx][j]
            f_ij = val - math.floor(val)
            new_row.append(-f_ij)
        new_row.append(Fraction(1))  # coefficient of g_k
        new_row.append(-max_frac)  # RHS = -f_0

        basis.append(cut_name)
        tableau.insert(-1, new_row)
        print_tableau(tableau, basis, headers)

        # Dual Simplex Step to restore feasibility
        print("--> Applying Dual Simplex to remove negative RHS...")
        while any(tableau[i][-1] < 0 for i in range(len(basis))):
            # Leaving variable: most negative RHS
            leave_row = min(range(len(basis)), key=lambda i: tableau[i][-1])
            # Entering variable: min | (Zj-Cj) / a_ij | for a_ij < 0
            ratios = []
            for j in range(len(headers) - 1):
                if tableau[leave_row][j] < 0:
                    ratios.append(
                        (abs(tableau[-1][j] / tableau[leave_row][j]), j)
                    )
            _, enter_col = min(ratios)

            basis[leave_row] = headers[enter_col]
            pivot_val = tableau[leave_row][enter_col]
            tableau[leave_row] = [x / pivot_val for x in tableau[leave_row]]
            for i in range(len(tableau)):
                if i != leave_row:
                    factor = tableau[i][enter_col]
                    tableau[i] = [
                        tableau[i][j] - factor * tableau[leave_row][j]
                        for j in range(len(headers))
                    ]

        cut_count += 1

    print("\n--- Final Integer Optimal Tableau ---")
    print_tableau(tableau, basis, headers)
    final_x1 = tableau[basis.index("x1")][-1] if "x1" in basis else 0
    final_x2 = tableau[basis.index("x2")][-1] if "x2" in basis else 0
    final_z = tableau[-1][-1]
    print(f"Optimal Integer Solution:")
    print(f"  Zee-shirts (x1)         = {final_x1}")
    print(f"  Button-down shirts (x2) = {final_x2}")
    print(f"  Maximum Daily Profit    = Rs. {final_z}")


def main():
    while True:
        print(" GOMORY'S INTEGER LPP SOLVER ")
       
        print("1. Display LPP Formulation (Part a)")
        print("2. Solve via Simplex & Gomory Cut (Part a & b)")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            display_formulation()
        elif choice == "2":
            solve_gomory_ilpp()
        elif choice == "3":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
