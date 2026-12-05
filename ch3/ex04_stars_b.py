"""Ο χρήστης εισάγει έναν ακέραιο που οορίει πόσα αστεράκια θα εμφανιστούν οριζόντια."""

# Data input
stars = int(input("Πόσα αστεράκια θέλετε να εμφανιστούν οριζόντια; "))

# Data processing and output
while stars > 0:
    print("*", end="")
    stars -= 1