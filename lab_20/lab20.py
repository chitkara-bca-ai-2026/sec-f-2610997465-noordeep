def add_log():
    task = input("Enter today's task: ")

    file = open("daily_log.txt", "a")
    file.write(task + "\n")
    file.close()

    print("Task logged successfully!")


def display_log():
    file = open("daily_log.txt", "r")

    print("\n----- Daily Log -----")

    for line in file:
        print(line.strip())

    file.close()


def clear_log():
    file = open("daily_log.txt", "w")
    file.close()

    print("All logs cleared!")


while True:

    print("\n==========================")
    print("    OFFICE DAILY LOG BOOK")
    print("==========================")

    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        add_log()

    elif choice == "2":
        display_log()

    
    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")