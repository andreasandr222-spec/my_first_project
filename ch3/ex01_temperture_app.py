"""Ο χρήστης εισάγει μια θερμοκρασία σε βαθμούς Κελσίου και το πρόγραμμα εμφανίζει αν η θερμοκρασία είναι κάτω από το
μηδέν."""

# Data input
temperature = int(input("Εισάγετε τη θερμοκρασία σε βαθμούς Κελσίου: "))

# Data processing
is_temp_below_zero = temperature < 0

# Data output
print("Η θερμοκρασία είναι κάτω από το μηδέν: ", is_temp_below_zero)