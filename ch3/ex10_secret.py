"""O χρήστης προσπαθεί να μαντέψει έναν αριθμό."""

# Data input
secret_number = 7
user_guess = int(input("Μάντεψε έναν αριθμό: "))

# Data processing and output
if user_guess == secret_number:
    print("Σωστά! Μάντεψες τον αριθμό.")
else:
    print("Λάθος! Δεν μάντεψες τον αριθμό.")