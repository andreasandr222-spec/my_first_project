"""Υπολογίζει το άθροισμα των ακεραίων από το 1 εώς το 10."""

# Data input
total_sum = 0
product = 1
i = 1

# Data processing and output
while i <= 10:
    total_sum += i
    product = product * i
print(f"Το άθροισμα των ακεραίων από το 1 εώς το 10 είναι: {total_sum:,}")
print(f"Το γινόμενο των ακεραίων από το 1 εώς το 10 είναι: {product:,}")