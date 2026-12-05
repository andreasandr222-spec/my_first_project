"""Το πρόγραμμα ελέγχει αν χιονίζει με βάση τη βροχή και τη θερμοκρασία."""

# Data input
rain = input("Βρέχει; (ναι/όχι): ").strip().lower()
temperature = int(input("Εισάγετε τη θερμοκρασία σε βαθμούς Κελσίου: "))

# Data processing
is_raining = rain == "ναι"
is_temp_below_zero = temperature < 0
is_snowing = is_raining and is_temp_below_zero

# Data output
print("Χιονίζει: ", is_snowing)