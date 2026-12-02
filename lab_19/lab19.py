def write_notes():
    notes = input("Enter your notes: ")

    with open("notes.txt", "w") as file:
        file.write(notes)

    print("Notes successfully saved to notes.txt")


def read_notes():
    try:
        with open("notes.txt", "r") as file:
            notes = file.read()

        print("\nSaved Notes:")
        print(notes)

    except FileNotFoundError:
        print("No notes found!")


while True:
    print("\n1. Write Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        write_notes()

    elif choice == "2":
        read_notes()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")