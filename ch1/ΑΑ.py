def calculator():
    print("Καλώς ήρθες στο κομπιουτεράκι!")
    print("Διαθέσιμες πράξεις: +, -, *, /")

    while True:
        num1 = input("Δώσε τον πρώτο αριθμό (ή 'q' για έξοδο): ")
        if num1.lower() == 'q':
            print("Έξοδος από το κομπιουτεράκι.")
            break
        num2 = input("Δώσε τον δεύτερο αριθμό: ")
        operation = input("Διάλεξε πράξη (+, -, *, /): ")

        try:
            num1 = float(num1)
            num2 = float(num2)

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 != 0:
                    result = num1 / num2
                else:
                    print("Σφάλμα: Διαίρεση με το 0 δεν γίνεται!")
                    continue
            else:
                print("Μη έγκυρη πράξη.")
                continue

            print(f"Αποτέλεσμα: {result}\n")

        except ValueError:
            print("Πρέπει να δώσεις αριθμούς!\n")

calculator()