"""Ελέγχει αν ένας αριθμός είναι άρτιος ή περιττός."""

# Data input
number = int(input("Δώσε έναν ακέραιο αριθμό: "))

# Data processing
is_even = number % 2 == 0

# Data output
print(f"Ο αριθμός {number} είναι άρτιος: {is_even}.")