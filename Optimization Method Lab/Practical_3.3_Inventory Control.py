import math
def show_parameters(D, Co, price, Ch, Cs):
    print("\n--- Given Inventory Cost Parameters ---")
    print(f"Annual Demand (D)             : {D} units/year")
    print(f"Ordering Cost (Co)            : Rs. {Co} per order")
    print(f"Unit Purchase Price (P)       : Rs. {price} per unit")
    print(f"Annual Carrying Cost (Ch)     : Rs. {Ch:.2f} per unit/year (20% of P)")
    print(f"Annual Backordering Cost (Cs) : Rs. {Cs:.2f} per unit/year (25% of P)")

def calculate_eoq_with_shortage(D, Co, Ch, Cs):
    # Basic EOQ without shortage
    eoq_basic = math.sqrt((2 * D * Co) / Ch)
    # EOQ with shortage allowed
    q_opt = eoq_basic * math.sqrt((Ch + Cs) / Cs)
    # Maximum inventory level
    i_max = q_opt * (Cs / (Ch + Cs))
    # Optimum backorder quantity
    s_opt = q_opt - i_max

    print("\n--- Part (a, b, c): Optimal Order, Backorder & Max Inventory ---")
    print(f"a) Optimum Lot Size to Buy (Q*)      : {q_opt:.2f} units")
    print(f"b) Optimum Back-Ordered Quantity (S*): {s_opt:.2f} units (approx. {round(s_opt)} units)")
    print(f"c) Maximum Inventory Level (I_max)   : {i_max:.2f} units (approx. {round(i_max)} units)")

def compare_backorder_policy(D, Co, Ch, Cs):
    # Total Annual Variable Cost WITHOUT shortage = sqrt(2 * D * Co * Ch)
    cost_no_shortage = math.sqrt(2 * D * Co * Ch)

    # Total Annual Variable Cost WITH shortage
    cost_with_shortage = cost_no_shortage * math.sqrt(Cs / (Ch + Cs))

    savings = cost_no_shortage - cost_with_shortage

    print("\n--- Part (d): Policy Recommendation & Cost Savings ---")
    print(f"Annual Inventory Cost (Without Backorder) : Rs. {cost_no_shortage:.2f}")
    print(f"Annual Inventory Cost (With Backorder)    : Rs. {cost_with_shortage:.2f}")
    print(f"Net Annual Cost Saving                    : Rs. {savings:.2f}/year")

    if savings > 0:
        print("\nRecommendation: YES, the dealer should adopt the back-ordering policy")
        print(f"because it saves Rs. {savings:.2f} every year (a 25.46% reduction in inventory cost).")
    else:
        print("\nRecommendation: Do NOT allow back-ordering.")


def main():
    D = 10000          # Annual demand
    Co = 10.0          # Ordering cost per order
    price = 20.0       # Price per unit
    Ch = 0.20 * price  # Carrying cost = 20% of Rs. 20 = Rs. 4
    Cs = 0.25 * price  # Backordering cost = 25% of Rs. 20 = Rs. 5

    while True:
        print("\n=====================================================")
        print("   EOQ WITH BACKORDERS SOLVER (PRACTICAL 3.3)        ")
        print("=====================================================")
        print("1. Display Given Inventory Parameters")
        print("2. Find Optimum Lot Size, Backorder & Max Inventory (Part a, b, c)")
        print("3. Evaluate Back-Ordering Policy & Annual Savings (Part d)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            show_parameters(D, Co, price, Ch, Cs)
        elif choice == "2":
            calculate_eoq_with_shortage(D, Co, Ch, Cs)
        elif choice == "3":
            compare_backorder_policy(D, Co, Ch, Cs)
        elif choice == "4":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please select between 1 and 4.")


if __name__ == "__main__":
    main()
