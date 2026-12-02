import numpy as np
def display_matrix(matrix):
    print("\n--- Payoff Matrix (From Player A's Perspective) ---")
    print("      B1    B2")
    strategies_A = ["A1", "A2", "A3"]
    for i in range(len(matrix)):
        print(f"{strategies_A[i]} : {matrix[i][0]:4d}  {matrix[i][1]:4d}")
def find_saddle_point(matrix):
    # Find minimum value in each row
    row_mins = [int(min(row)) for row in matrix]
    maximin = max(row_mins)
    # Find maximum value in each column
    col_maxs = [int(max(matrix[:, j])) for j in range(matrix.shape[1])]
    minimax = min(col_maxs)
    print(f"\nRow Minimums: {row_mins}  --> Maximin = {maximin}")
    print(f"Col Maximums: {col_maxs}  --> Minimax = {minimax}")
    if maximin == minimax:
        row_idx = row_mins.index(maximin)
        col_idx = col_maxs.index(minimax)
        print("\n[Result] Saddle Point Exists! (Pure Strategy Game)")
        print(f"Optimum Strategy for Player A : A{row_idx + 1}")
        print(f"Optimum Strategy for Player B : B{col_idx + 1}")
        print(f"Value of the Game (V)         : Rs. {maximin}")
    else:
        print("\n[Result] No Saddle Point! Mixed Strategy is required.")
def check_strategy_type(matrix):
    row_mins = [min(row) for row in matrix]
    col_maxs = [max(matrix[:, j]) for j in range(matrix.shape[1])]
    if max(row_mins) == min(col_maxs):
        print("\nGame Type: Pure Strategy.")
        print(
            "Probability for Player A: [0, 1, 0] (Always play A2)")
        print(
            "Probability for Player B: [1, 0]    (Always play B1)")
    else:
        print("\nGame Type: Mixed Strategy (Use Dominance & Odds Method).")

def main():
    # Payoff Matrix from the given problem statement
    payoff = np.array([[-1, 6], [2, 4], [-2, -6]])

    while True:
        print("   GAME THEORY SOLVER")
        print("1. Display Payoff Matrix")
        print("2. Find Saddle Point & Optimum Strategies")
        print("3. Show Strategy Probabilities")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            display_matrix(payoff)
        elif choice == "2":
            find_saddle_point(payoff)
        elif choice == "3":
            check_strategy_type(payoff)
        elif choice == "4":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please select between 1 and 4.")

if __name__ == "__main__":
    main()
