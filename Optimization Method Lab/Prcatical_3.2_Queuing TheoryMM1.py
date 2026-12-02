def probability_to_wait(lam, mu):
    # Probability that booth is occupied = lambda / mu
    prob_wait = lam / mu
    print("\n--- Part (a): Probability of Waiting ---")
    print(f"Arrival Rate (lambda) : {lam:.2f} customers/min ({lam*60:.0f}/hr)")
    print(f"Service Rate (mu)     : {mu:.4f} customers/min ({mu*60:.0f}/hr)")
    print(f"Probability a customer has to wait : {prob_wait:.2f} (or {prob_wait*100:.0f}%)")

def avg_non_empty_queue(lam, mu):
    # Average length of non-empty queue (Ln) = mu / (mu - lambda)
    ln = mu / (mu - lam)
    print("\n--- Part (b): Average Length of Non-Empty Queues ---")
    print(f"Average length of non-empty queues (Ln) : {ln:.2f} customers (10/7)")

def second_booth_threshold(lam, mu, target_wq):
    # Solving Wq = lam_new / (mu * (mu - lam_new)) = target_wq
    # => lam_new = (target_wq * mu^2) / (1 + target_wq * mu)
    lam_new = (target_wq * (mu**2)) / (1 + target_wq * mu)

    old_per_hr = lam * 60
    new_per_hr = lam_new * 60
    increase_per_hr = new_per_hr - old_per_hr

    old_inter_arrival = 1 / lam
    new_inter_arrival = 1 / lam_new
    time_reduction = old_inter_arrival - new_inter_arrival

    print("\n--- Part (c): Justification for Second Booth (Wq >= 3 mins) ---")
    print(f"Required Arrival Rate (lambda_new)  : {lam_new:.4f} customers/min ({new_per_hr:.1f} customers/hr)")
    print(f"Increase in Customer Flow           : +{increase_per_hr:.1f} customers/hour (from 6 to 10/hr)")
    print(f"Inter-arrival Time Reduction        : {time_reduction:.1f} minutes (from {old_inter_arrival:.0f} mins down to {new_inter_arrival:.0f} mins)")


def phone_utilization(lam, mu):
    rho = lam / mu
    print("\n--- Part (d): Fraction of Day Phone is in Use ---")
    print(f"Utilization Factor (rho) : {rho:.2f} (or 3/10 = {rho*100:.0f}% of the day)")


def main():
    # Mean inter-arrival time = 10 mins => lambda = 1/10 per min
    lam = 1.0 / 10.0
    # Mean call duration = 3 mins => mu = 1/3 per min
    mu = 1.0 / 3.0
    target_wait_mins = 3.0

    while True:
        print("\n==================================================")
        print("   TELEPHONE BOOTH QUEUING SOLVER (PRACTICAL 3.2) ")
        print("==================================================")
        print("1. Probability that an arriving person waits (Part a)")
        print("2. Average length of non-empty queues (Part b)")
        print("3. Flow increase needed for a second booth (Part c)")
        print("4. Fraction of day phone is in use (Part d)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            probability_to_wait(lam, mu)
        elif choice == "2":
            avg_non_empty_queue(lam, mu)
        elif choice == "3":
            second_booth_threshold(lam, mu, target_wait_mins)
        elif choice == "4":
            phone_utilization(lam, mu)
        elif choice == "5":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()
