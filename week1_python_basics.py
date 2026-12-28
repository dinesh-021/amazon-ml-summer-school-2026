"""
Amazon ML Summer School 2026 — Week 1 Practice Exercises
Domain 1: AI & Data Intelligence
Covers: variables, data types, input/output, and 5 conditional/loop exercises.
"""

# --- Part A: Variables, Data Types & Basic I/O ---
def part_a_basics():
    student_name = input("Enter your name: ").strip()
    modules_done = int(input("How many study modules completed today? "))
    hours_spent = float(input("Hours spent studying: "))
    ready_for_week2 = modules_done >= 1 and hours_spent > 0

    print("\n--- Study Summary ---")
    print(f"Name ({type(student_name).__name__}): {student_name}")
    print(f"Modules ({type(modules_done).__name__}): {modules_done}")
    print(f"Hours ({type(hours_spent).__name__}): {hours_spent:.2f}")
    print(f"On track ({type(ready_for_week2).__name__}): {ready_for_week2}")


# --- Exercise 1: Classify a numeric score into a readiness band ---
def exercise_1_score_band(score):
    if score < 0 or score > 100:
        return "Invalid score"
    if score >= 80:
        return "Strong foundation"
    elif score >= 50:
        return "Moderate - revise weak topics"
    return "Needs basics review"


# --- Exercise 2: Count values above a threshold in a list ---
def exercise_2_count_above_threshold(readings, threshold):
    count = 0
    for val in readings:
        if val > threshold:
            count += 1
    return count


# --- Exercise 3: Compute running average with a while loop ---
def exercise_3_positive_average(values):
    idx = 0
    total = 0.0
    valid_count = 0
    while idx < len(values):
        if values[idx] >= 0:
            total += values[idx]
            valid_count += 1
        idx += 1
    return (total / valid_count) if valid_count > 0 else 0.0


# --- Exercise 4: Print frequency of odd vs even integers ---
def exercise_4_odd_even_counts(numbers):
    even = 0
    odd = 0
    for n in numbers:
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


# --- Exercise 5: Simple mini-max scan without built-in min/max ---
def exercise_5_min_max_range(values):
    if not values:
        return None, None, None
    low = values[0]
    high = values[0]
    for v in values[1:]:
        if v < low:
            low = v
        if v > high:
            high = v
    return low, high, high - low


def run_demo():
    print("Exercise 1 (score=72):", exercise_1_score_band(72))
    sample = [12, 45, 7, 68, 30, 91, 24]
    print("Exercise 2 (>30 count):", exercise_2_count_above_threshold(sample, 30))
    mixed = [10, -5, 20, 30, -2, 40]
    print("Exercise 3 (avg of non-negative):", exercise_3_positive_average(mixed))
    even, odd = exercise_4_odd_even_counts(sample)
    print(f"Exercise 4 (even={even}, odd={odd})")
    low, high, spread = exercise_5_min_max_range(sample)
    print(f"Exercise 5 (min={low}, max={high}, range={spread})")


if __name__ == "__main__":
    run_demo()
    # Uncomment the line below to test interactive I/O:
    # part_a_basics()
