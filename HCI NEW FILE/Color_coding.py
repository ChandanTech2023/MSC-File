import random
import time

ALERT_TYPES = {
    "CRITICAL": "\U0001F534 CRITICAL",  # Red Circle
    "WARNING":  "\U0001F7E1 WARNING",   # Yellow Circle
    "INFO":     "\U0001F535 INFO",      # Blue Circle
    "SUCCESS":  "\U0001F7E2 SUCCESS"    # Green Circle
}
ALERT_KEYS = list(ALERT_TYPES.keys())


def generate_alerts(count=5):
    # Generates a random list alert types
    return [random.choice(ALERT_KEYS) for _ in range(count)]


def run_monochrome_test(num_trials=4):

    print(" PHASE 1: TEST performance WITHOUT VISUAL CODING  ")
    print("=" * 40)
    print("Instruction: Read the Text and count the asked alert category.")
    input("Press ENTER when you are ready to start Phase 1...")

    correct_count = 0

    for trial in range(1, num_trials + 1):
        alerts = generate_alerts(count=7)
        
        # Randomly select ANY target alert types
        target_alert = random.choice(ALERT_KEYS)
        actual_target_count = alerts.count(target_alert)

        # Display plain text stream
        display_text = " | ".join(alerts)
        print(f"\n[Trial {trial}/{num_trials}]")
        print(f"Alert Stream: [ {display_text} ]")

        start_time = time.time()
        try:
            user_input = int(input(f"Enter count of '{target_alert}' alerts: ").strip())
        except ValueError:
            user_input = -1  # Invalid input counts as wrong answer

        response_time = round(time.time() - start_time, 2)

        if user_input == actual_target_count:
            print(f"-> Correct! (Time: {response_time}s)")
            correct_count += 1
        else:
            print(f"-> Incorrect! (Actual count of '{target_alert}' was {actual_target_count})")

    return correct_count, num_trials


def run_visual_coded_test(num_trials=4):
    print("\n" + "=" * 50)
    print(" PHASE 2: TEST performance WITH VISUAL CODING (All Colors / Unicode Markers) ")
    print("=" * 50)
    input("Press ENTER when you are ready to start Phase 2...")

    correct_count = 0

    for trial in range(1, num_trials + 1):
        alerts = generate_alerts(count=7)
        
        target_alert = random.choice(ALERT_KEYS)
        actual_target_count = alerts.count(target_alert)

        # Map plain text to Unicode visually coded representations
        visual_alerts = [ALERT_TYPES[key] for key in alerts]
        display_text = " | ".join(visual_alerts)

        print(f"\n[Trial {trial}/{num_trials}]")
        print(f"Alert Stream: [ {display_text} ]")

        start_time = time.time()
        try:
            target_display_name = ALERT_TYPES[target_alert]
            user_input = int(input(f"Enter count of '{target_display_name}' alerts: ").strip())
        except ValueError:
            user_input = -1

        response_time = round(time.time() - start_time, 2)

        if user_input == actual_target_count:
            print(f"-> Correct! (Time: {response_time}s)")
            correct_count += 1
        else:
            print(f"-> Incorrect! (Actual count of '{target_alert}' was {actual_target_count})")

    return correct_count, num_trials


def calculate_accuracy(correct, total):
    """Calculates accuracy percentage."""
    if total == 0:
        return 0
    return (correct / total) * 100


def display_results(mono_correct, mono_total, visual_correct, visual_total):
    """Displays comparative accuracy for both conditions."""
    mono_acc = calculate_accuracy(mono_correct, mono_total)
    visual_acc = calculate_accuracy(visual_correct, visual_total)
    diff = visual_acc - mono_acc

    print("                  EXPERIMENTAL RESULTS                          ")
    print("=" * 50)
    print(f"{'UI Condition':<30} | {'Correct / Total':<15} | {'Accuracy (%)':<12}")
    print("-" * 50)
    print(f"{'Without Visual Coding':<30} | {f'{mono_correct}/{mono_total}':<15} | {mono_acc:.2f}%")
    print(f"{'With All Colors Coded':<30} | {f'{visual_correct}/{visual_total}':<15} | {visual_acc:.2f}%")
    print("-" * 50)

    print(f"\nAccuracy Improvement: {diff:+.2f}%")

    if diff > 0:
        print("\nConclusion: Multi-color visual coding significantly IMPROVED overall user accuracy.")
    elif diff < 0:
        print("\nConclusion: Visual coding DID NOT improve user accuracy in this test instance.")
    else:
        print("\nConclusion: Both UI conditions resulted in EQUAL user accuracy.")
    print("=" * 50)


def main():
    num_trials = 3  

    # Run Condition 1: Plain Text (No Color)
    mono_correct, mono_total = run_monochrome_test(num_trials=num_trials)

    # Run Condition 2: Visually Coded (4 Colors)
    visual_correct, visual_total = run_visual_coded_test(num_trials=num_trials)

    # Display results comparison
    display_results(mono_correct, mono_total, visual_correct, visual_total)


if __name__ == "__main__":
    main()
