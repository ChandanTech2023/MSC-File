def display_jobs(jobs):
    print("\n--- Given Job Processing Times (in Hours) ---")
    print("Job No.   : ", end="")
    for j in jobs:
        print(f"J{j[0]:<4}", end="")
    print("\nMachine I : ", end="")
    for j in jobs:
        print(f"{j[1]:<5}", end="")
    print("\nMachine II: ", end="")
    for j in jobs:
        print(f"{j[2]:<5}", end="")
    print()

def johnsons_algorithm(jobs):
    remaining = [list(j) for j in jobs]
    n = len(remaining)
    sequence = [None] * n
    left = 0
    right = n - 1

    while remaining:
        # Find minimum time among both Machine I (index 1) and Machine II (index 2)
        min_time = float("inf")
        best_job = None
        machine = 0
        for job in remaining:
            if job[1] < min_time:
                min_time = job[1]
                best_job = job
                machine = 1
            if job[2] < min_time:
                min_time = job[2]
                best_job = job
                machine = 2

        # Place on left if Machine I, else on right if Machine II
        if machine == 1:
            sequence[left] = best_job
            left += 1
        else:
            sequence[right] = best_job
            right -= 1

        remaining.remove(best_job)
    return sequence


def calculate_elapsed_time(sequence):
    m1_time = 0
    m2_time = 0
    m1_idle = 0
    m2_idle = 0

    print("\n--- Optimal Schedule & Time Table ---")
    print("Job | M1 In - Out | M2 In - Out | M2 Idle")
    print("-" * 43)

    for job in sequence:
        job_id, t1, t2 = job

        # Machine I runs continuously without waiting
        m1_in = m1_time
        m1_out = m1_in + t1
        m1_time = m1_out

        # Machine II waits if Machine I hasn't finished the job yet
        m2_in = max(m1_out, m2_time)
        idle = m2_in - m2_time
        m2_idle += idle
        m2_out = m2_in + t2
        m2_time = m2_out

        print(
            f"J{job_id:<2} | {m1_in:3d}  - {m1_out:3d}  | {m2_in:3d}  - {m2_out:3d}  |   {idle:2d}"
        )

    # Machine I sits idle after finishing all jobs until Machine II finishes
    m1_idle = m2_time - m1_time

    print("-" * 43)
    print(f"Minimum Total Elapsed Time : {m2_time} hours")
    print(f"Idle Time for Machine I    : {m1_idle} hours")
    print(f"Idle Time for Machine II   : {m2_idle} hours")


def main():
    # Format: (Job_ID, Machine_I_Time, Machine_II_Time)
    jobs = [(1, 5, 7), (2, 9, 4), (3, 4, 8), (4, 7, 3), (5, 8, 9), (6, 6, 5)]
    optimal_seq = []

    while True:
        print("1. Display Given Job Table")
        print("2. Find Optimal Job Sequence (Johnson's Rule)")
        print("3. Calculate Total Elapsed Time & Idle Times")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            display_jobs(jobs)
        elif choice == "2":
            optimal_seq = johnsons_algorithm(jobs)
            seq_names = [f"J{j[0]}" for j in optimal_seq]
            print("\nOptimal Job Sequence:", " -> ".join(seq_names))
        elif choice == "3":
            if not optimal_seq:
                optimal_seq = johnsons_algorithm(jobs)
            calculate_elapsed_time(optimal_seq)
        elif choice == "4":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Please enter 1 to 4.")


if __name__ == "__main__":
    main()
