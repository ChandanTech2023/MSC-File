from fractions import Fraction

def show_kkt_equations():
    print("\n--- Step 1: Kuhn-Tucker (KKT) Linear System for Wolfe's Method ---")
    print("Original Objective : Max Z = 4x1 + 6x2 - 2x1^2 - 2x1*x2 - 2x2^2")
    print("Original Constraint: x1 + 2x2 <= 2  (x1, x2 >= 0)")
    print("\nLinearized KKT Equations (with Artificial Variables A1, A2):")
    print("  1) 4x1 + 2x2 +  lambda - v1           + A1      = 4")
    print("  2) 2x1 + 4x2 + 2lambda      - v2           + A2 = 6")
    print("  3)  x1 + 2x2                     + s1           = 2")
    print("\nComplementary Slackness (Restricted Entry Rule):")
    print("  x1*v1 = 0,   x2*v2 = 0,   lambda*s1 = 0")


def print_tableau(tableau, basis, headers):
    print("\n" + "-" * 86)
    print(f"{'Basis':<6} | " + " | ".join(f"{h:<6}" for h in headers))
    print("-" * 86)
    for i, b in enumerate(basis):
        row_str = " | ".join(f"{str(val):<6}" for val in tableau[i])
        print(f"{b:<6} | {row_str}")
    zj_cj = " | ".join(f"{str(val):<6}" for val in tableau[-1])
    print("-" * 86)
    print(f"{'Zj-Cj':<6} | {zj_cj}")
    print("-" * 86)


def solve_wolfes_method():
    # Columns: x1, x2, lam, v1, v2, s1, A1, A2, RHS
    headers = ["x1", "x2", "lam", "v1", "v2", "s1", "A1", "A2", "RHS"]
    basis = ["A1", "A2", "s1"]

    # Complementary pairs that cannot be in the basis simultaneously
    complementary = {
        "x1": "v1", "v1": "x1",
        "x2": "v2", "v2": "x2",
        "lam": "s1", "s1": "lam"
    }

    # Phase I Objective: Minimize W = A1 + A2  <=> Maximize -W = -A1 - A2
    # Initial Zj - Cj for non-basic vars = sum of A1 and A2 rows (since C_A1 = C_A2 = -1)
    tableau = [
        [Fraction(4), Fraction(2), Fraction(1), Fraction(-1), Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(4)],
        [Fraction(2), Fraction(4), Fraction(2), Fraction(0), Fraction(-1), Fraction(0), Fraction(0), Fraction(1), Fraction(6)],
        [Fraction(1), Fraction(2), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(2)],
        # Zj - Cj row (for Max -W): positive values mean W can still decrease
        [Fraction(6), Fraction(6), Fraction(3), Fraction(-1), Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(10)],
    ]

    print("\n--- Initial Wolfe's Simplex Tableau ---")
    print_tableau(tableau, basis, headers)

    iteration = 1
    while True:
        # Find eligible entering variables (Zj - Cj > 0 and complementary partner not in basis)
        candidates = []
        for j in range(len(headers) - 3):  # Exclude A1, A2, RHS
            var_name = headers[j]
            partner = complementary.get(var_name)
            if tableau[-1][j] > 0 and partner not in basis:
                candidates.append((tableau[-1][j], j))

        if not candidates:
            break

        # Choose variable with largest positive Zj - Cj
        _, pivot_col = max(candidates)

        # Minimum ratio test for leaving variable
        ratios = []
        for i in range(len(basis)):
            if tableau[i][pivot_col] > 0:
                ratios.append((tableau[i][-1] / tableau[i][pivot_col], i))
        _, pivot_row = min(ratios)

        print(f"\n[Iteration {iteration}] Entering: {headers[pivot_col]}, Leaving: {basis[pivot_row]}")
        basis[pivot_row] = headers[pivot_col]

        # Pivot row normalization
        pivot_val = tableau[pivot_row][pivot_col]
        tableau[pivot_row] = [x / pivot_val for x in tableau[pivot_row]]

        # Row operations for all other rows
        for i in range(len(tableau)):
            if i != pivot_row:
                factor = tableau[i][pivot_col]
                tableau[i] = [
                    tableau[i][j] - factor * tableau[pivot_row][j]
                    for j in range(len(headers))
                ]

        print_tableau(tableau, basis, headers)
        iteration += 1

    # Extract final optimal values
    x1 = tableau[basis.index("x1")][-1] if "x1" in basis else Fraction(0)
    x2 = tableau[basis.index("x2")][-1] if "x2" in basis else Fraction(0)
    lam = tableau[basis.index("lam")][-1] if "lam" in basis else Fraction(0)

    # Calculate Objective Function Z = 4x1 + 6x2 - 2x1^2 - 2x1*x2 - 2x2^2
    z_max = 4 * x1 + 6 * x2 - 2 * (x1**2) - 2 * x1 * x2 - 2 * (x2**2)

    print("\n================ FINAL OPTIMAL SOLUTION ================")
    print(f"x1            = {x1}  ({float(x1):.4f})")
    print(f"x2            = {x2}  ({float(x2):.4f})")
    print(f"Lagrange (lam)= {lam}  ({float(lam):.4f})")
    print(f"Maximum Z     = {z_max} ({float(z_max):.4f})")
    print("========================================================")


def main():
    while True:
        print("\n=====================================================")
        print("   WOLFE'S QUADRATIC PROGRAMMING SOLVER (4.1)        ")
        print("=====================================================")
        print("1. Show Kuhn-Tucker (KKT) Linearized Equations")
        print("2. Solve Quadratic Problem via Wolfe's Method")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            show_kkt_equations()
        elif choice == "2":
            solve_wolfes_method()
        elif choice == "3":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
