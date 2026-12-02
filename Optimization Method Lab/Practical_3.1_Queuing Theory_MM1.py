def show_assumptions():
    print("\n--- Standard M/M/1 Queuing Model Assumptions ---")
    print("1. Arrivals follow a Poisson process (random arrivals).")
    print("2. Service times follow an Exponential distribution.")
    print("3. Single server (1 clerk) with First-Come, First-Served (FCFS).")
    print("4. Infinite calling population and infinite waiting space.")
    print("5. System is in steady state (Arrival rate < Service rate).")

def current_system_metrics(lam, mu1):
    # Lq = Average queue length, Wq = Average waiting time in queue
    lq = (lam**2) / (mu1 * (mu1 - lam))
    wq_hours = lam / (mu1 * (mu1 - lam))
    wq_mins = wq_hours * 60

    print("\n--- Current System Performance (Without Computer) ---")
    print(f"Arrival Rate (lambda)               : {lam} customers/hour")
    print(f"Service Rate (mu)                   : {mu1} customers/hour")
    print(
        f"a) Avg. customers waiting in queue  : {lq:.2f} customers (4/3)"
    )
    print(
        f"b) Avg. waiting time before service : {wq_hours:.4f} hours ({wq_mins:.2f} minutes)")
def evaluate_computer_system(lam, mu1, new_service_mins, cost_paise_per_min, work_hours):
    # Old system calculations
    wq1_mins = (lam / (mu1 * (mu1 - lam))) * 60
    total_customers = lam * work_hours
    total_wait_old = total_customers * wq1_mins

    # New system calculations (service time = 3 mins -> mu2 = 60/3 = 20/hr)
    mu2 = 60 / new_service_mins
    lq2 = (lam**2) / (mu2 * (mu2 - lam))
    wq2_mins = (lam / (mu2 * (mu2 - lam))) * 60
    total_wait_new = total_customers * wq2_mins

    time_saved = total_wait_old - total_wait_new
    # Additional system cost based on waiting minutes (12 paise = Rs. 0.12)
    daily_additional_cost = total_wait_new * (cost_paise_per_min / 100)

    print("\n--- Part (c): Computer System Evaluation (8-Hour Day) ---")
    print(f"New Service Rate (mu2)              : {mu2:.1f} customers/hour")
    print(f"New Avg. Queue Length (Lq)          : {lq2:.2f} customers")
    print(f"New Avg. Waiting Time (Wq)          : {wq2_mins:.2f} minutes")
    print(f"Total Customers per Day             : {total_customers} customers")
    print(f"Total Customer Waiting (Old System) : {total_wait_old:.0f} minutes/day")
    print(f"Total Customer Waiting (New System) : {total_wait_new:.0f} minutes/day")
    print(f"Total Waiting Time Saved            : {time_saved:.0f} minutes/day (80% reduction)")
    print(f"Additional Cost of New System       : Rs. {daily_additional_cost:.2f}/day")
    print("\nDecision: YES, the company should install the computer system because")
    print("it cuts customer waiting time by 80% (from 10 mins to 2 mins) at a very")
    print(f"nominal additional cost of just Rs. {daily_additional_cost:.2f} per day.")


def main():
    lam = 8.0               # 8 customers per hour
    mu1 = 12.0              # 12 customers per hour (5 mins per customer)
    new_service_mins = 3.0  # 3 minutes with computer
    cost_paise = 12.0       # 12 paise per minute spent waiting
    work_hours = 8          # 8-hour working day

    while True:
        print("\n==================================================")
        print("   QUEUING THEORY M/M/1 Solver    ")
        print("==================================================")
        print("1. State Model Assumptions")
        print("2. Find Avg. Queue Length & Waiting Time (Part a & b)")
        print("3. Evaluate Computer System Installation (Part c)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            show_assumptions()
        elif choice == "2":
            current_system_metrics(lam, mu1)
        elif choice == "3":
            evaluate_computer_system(lam, mu1, new_service_mins, cost_paise, work_hours)
        elif choice == "4":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter 1 to 4.")


if __name__ == "__main__":
    main()
