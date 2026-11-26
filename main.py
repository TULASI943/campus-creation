
# Campus Event Seating and Entry Validation

registered_ids = [
    "NIAT101", "NIAT102", "NIAT103",
    "NIAT104", "NIAT105", "NIAT106",
    "NIAT107", "NIAT108", "NIAT109",
    "NIAT110"
]

rows = 3
columns = 4
total_capacity = rows * columns

# Create empty seating arrangement
seats = []

for i in range(rows):
    row = []
    for j in range(columns):
        row.append(None)
    seats.append(row)

# Assign seats to registered students
student_index = 0

for i in range(rows):
    for j in range(columns):
        if student_index < len(registered_ids):
            seats[i][j] = registered_ids[student_index]
            student_index = student_index + 1

entered_ids = []

print("\n===== CAMPUS EVENT SEATING =====")

# Display seating arrangement
for i in range(rows):
    for j in range(columns):
        if seats[i][j] == None:
            print("Empty", end="   ")
        else:
            print(seats[i][j], end="   ")
    print()

# Menu-driven entry validation
while True:

    print("\n===== EVENT ENTRY MENU =====")
    print("1. Validate Ticket")
    print("2. Display Seating")
    print("3. Event Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        ticket_id = input("Enter Registration ID: ")

        if ticket_id not in registered_ids:
            print("Entry Rejected: Invalid Registration ID")

        elif ticket_id in entered_ids:
            print("Entry Rejected: Duplicate Ticket Entry")

        else:
            entered_ids.append(ticket_id)
            print("Entry Successful!")
            print("Welcome to the Campus Event.")

    elif choice == "2":

        print("\n===== SEATING ARRANGEMENT =====")

        for i in range(rows):
            for j in range(columns):
                if seats[i][j] == None:
                    print("Empty", end="   ")
                else:
                    print(seats[i][j], end="   ")
            print()

    elif choice == "3":

        occupied_seats = len(registered_ids)
        available_seats = total_capacity - occupied_seats

        print("\n===== EVENT SUMMARY =====")
        print("Total Seating Capacity:", total_capacity)
        print("Registered Students:", occupied_seats)
        print("Students Entered:", len(entered_ids))
        print("Available Seating Capacity:", available_seats)
        print("Remaining Registered Students:",
              occupied_seats - len(entered_ids))

    elif choice == "4":

        print("\nThank you!")
        print("Campus Event Entry System Closed.")
        break

    else:
        print("Invalid Choice! Select 1 to 4.")
