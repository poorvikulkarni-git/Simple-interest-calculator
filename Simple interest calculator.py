def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_simple_interest(principal, rate, time):
    simple_interest = (principal * rate * time) / 100
    total_amount = principal + simple_interest
    return simple_interest, total_amount

def main():
    print("=== Simple Interest Calculator ===")
    principal = get_positive_number("Enter Principal Amount (P): ")
    rate = get_positive_number("Enter Annual Rate of Interest (%) (R): ")
    time = get_positive_number("Enter Time in Years (T): ")
    interest, total = calculate_simple_interest(principal, rate, time)
    print("\n--- Result ---")
    print(f"Principal Amount : {principal:.2f}")
    print(f"Rate of Interest : {rate:.2f}%")
    print(f"Time Period      : {time:.2f} years")
    print(f"Simple Interest  : {interest:.2f}")
    print(f"Total Amount     : {total:.2f}")

if __name__ == "__main__":
    main()
