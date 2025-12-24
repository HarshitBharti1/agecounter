age = input("Enter your age: ")

if not age.isdigit():
    print("Error: Age must be a positive number.")
else:
    age = int(age)

    if age <= 0 or age > 120:
        print("Error: Please enter a valid age between 1 and 120.")
    else:
        print("Age entered is valid.")

        if age % 2 == 0:
            print("The age entered is an even number.")
        else:
            print("The age entered is an odd number.")
