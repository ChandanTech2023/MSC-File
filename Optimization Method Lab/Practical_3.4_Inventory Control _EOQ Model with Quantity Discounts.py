import math
def calculate_total_cost(D, Q, Co, price, carry_rate):
    Ch = carry_rate * price
    purchase_cost = D * price
    ordering_cost = (D / Q) * Co
    carrying_cost = (Q / 2) * Ch
    total_cost = purchase_cost + ordering_cost + carrying_cost
    return {
        "Q": Q,
        "price": price,
        "Ch": Ch,
        "purchase": purchase_cost,
        "ordering": ordering_cost,
        "carrying": carrying_cost,
        "total": total_cost,
    }

def show_cost_breakdown(title, res):
    print(f"\n--- {title} ---")
    print(f"Order Quantity (Q)        : {res['Q']:.0f} units")
    print(f"Unit Price (P)            : Rs. {res['price']:.2f}")
    print(f"Annual Carrying Cost/unit : Rs. {res['Ch']:.2f}")
    print(f"  1. Annual Purchase Cost : Rs. {res['purchase']:,.2f}")
    print(f"  2. Annual Ordering Cost : Rs. {res['ordering']:,.2f}")
    print(f"  3. Annual Carrying Cost : Rs. {res['carrying']:,.2f}")
    print(f"  ----------------------------------------")
    print(f"  Total Annual Cost       : Rs. {res['total']:,.2f}")

def compare_all_policies(D, Co, normal_price, discount_rate, carry_rate, past_Q, manager_Q):
    # 1. Past Policy
    res_past = calculate_total_cost(D, past_Q, Co, normal_price, carry_rate)

    # 2. True EOQ Policy (without discount)
    Ch_normal = carry_rate * normal_price
    eoq = math.sqrt((2 * D * Co) / Ch_normal)
    res_eoq = calculate_total_cost(D, eoq, Co, normal_price, carry_rate)

    # 3. Purchase Manager's Discount Policy
    disc_price = normal_price * (1 - discount_rate)
    res_mgr = calculate_total_cost(D, manager_Q, Co, disc_price, carry_rate)

    print("\n============================================================")
    print("               ANNUAL COST COMPARISON SUMMARY               ")
    print("============================================================")
    print(f"{'Policy':<28} | {'Order Q':<8} | {'Total Annual Cost':<18}")
    print("-" * 60)
    print(f"{'1. Past Policy (No Disc.)':<28} | {res_past['Q']:<8.0f} | Rs. {res_past['total']:,.2f}")
    print(f"{'2. True EOQ (No Disc.)':<28} | {res_eoq['Q']:<8.0f} | Rs. {res_eoq['total']:,.2f}")
    print(f"{'3. Manager Policy (10% Disc)':<28} | {res_mgr['Q']:<8.0f} | Rs. {res_mgr['total']:,.2f}")
    print("-" * 60)

    save_vs_past = res_past["total"] - res_mgr["total"]
    save_vs_eoq = res_eoq["total"] - res_mgr["total"]

    print(f"\nSavings compared to Past Policy (Q=200) : Rs. {save_vs_past:,.2f}/year")
    print(f"Savings compared to True EOQ (Q=100)    : Rs. {save_vs_eoq:,.2f}/year")

    if save_vs_eoq > 0:
        print("\nConclusion: YES, the Purchase Manager is FULLY JUSTIFIED.")
        print(f"His decision saves the company Rs. {save_vs_past:,.2f} compared to last year")
        print(f"and Rs. {save_vs_eoq:,.2f} compared to the standard EOQ policy.")
    else:
        print("\nConclusion: NO, the discount does not justify the extra holding cost.")


def main():
    D = 8 * 200             # 1,600 units per year
    Co = 500.0              # Rs. 500 per order
    normal_price = 400.0    # Rs. 400 per unit
    discount_rate = 0.10    # 10% discount
    carry_rate = 0.40       # 40% carrying cost
    past_Q = 200            # Last year's order size
    manager_Q = 500         # Manager's proposed order size

    while True:
        print("\n=====================================================")
        print("  QUANTITY DISCOUNT EOQ SOLVER (PRACTICAL 3.4)       ")
        print("=====================================================")
        print("1. View Past Policy & Standard EOQ Costs (No Discount)")
        print("2. View Purchase Manager's Policy Cost (10% Discount)")
        print("3. Compare Policies & Evaluate Manager's Decision")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            res_past = calculate_total_cost(D, past_Q, Co, normal_price, carry_rate)
            show_cost_breakdown("Past Policy (Q = 200, No Discount)", res_past)

            Ch_normal = carry_rate * normal_price
            eoq = math.sqrt((2 * D * Co) / Ch_normal)
            res_eoq = calculate_total_cost(D, eoq, Co, normal_price, carry_rate)
            show_cost_breakdown("Optimal EOQ Policy (Q = 100, No Discount)", res_eoq)

        elif choice == "2":
            disc_price = normal_price * (1 - discount_rate)
            res_mgr = calculate_total_cost(D, manager_Q, Co, disc_price, carry_rate)
            show_cost_breakdown("Purchase Manager's Policy (Q = 500, 10% Discount)", res_mgr)

        elif choice == "3":
            compare_all_policies(D, Co, normal_price, discount_rate, carry_rate, past_Q, manager_Q)

        elif choice == "4":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter 1 to 4.")


if __name__ == "__main__":
    main()
