import datetime

#GlobalVariables
donors = []
donation_goal = None


#DonorClass
class Donor:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount
        self.active = True
        self.date = datetime.date.today()

    def display(self):
        print(f"{self.name} - ${self.amount:.2f} on {self.date}")

    def receipt(self):
        print(f"Receipt: Thank you, {self.name}, for donating ${self.amount:.2f}!")


#Menu
def show_menu():
    print("\n=== Donations for the Organization ===")
    print("1. Add Donor")
    print("2. List Donors")
    print("3. Search Donations by Donor")
    print("4. Edit Donations by Donor")
    print("5. Deactivate Donor")
    print("6. Set Donation Goal")
    print("7. Monthly Report")
    print("8. Exit")
    print()


#AddDonor
def add_donor():
    name = input("Enter donor name: ").strip()

    try:
        amount = float(input("Enter donation amount: "))

        if amount <= 0:
            print("Donation amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid donation amount.")
        return

    donor = Donor(name, amount)
    donors.append(donor)

    with open("donations.txt", "a") as file:
        file.write(f"{donor.name},{donor.amount},{donor.date}\n")

    print(f"\nDonor {name} added successfully!")
    donor.receipt()


#ListDonors
def list_donors():
    print("\n=== Active Donors ===")

    total = 0
    found = False

    for donor in donors:
        if donor.active:
            donor.display()
            total += donor.amount
            found = True

    if not found:
        print("No active donors found.")
    else:
        print(f"\nTotal Active Donations: ${total:.2f}")


#SearchDonor
def search_donation_by_donor():
    name = input("Enter donor name to search: ").strip()

    found = False

    for donor in donors:
        if donor.name.lower() == name.lower():
            donor.display()
            found = True

    if not found:
        print("No donations found for that donor.")


#EditDonation
def edit_donation_by_donor():
    name = input("Enter donor name to edit: ").strip()

    for donor in donors:
        if donor.name.lower() == name.lower():

            print(f"Current Donation: ${donor.amount:.2f}")

            try:
                new_amount = float(input("Enter new donation amount: "))

                if new_amount <= 0:
                    print("Donation amount must be greater than zero.")
                    return

                donor.amount = new_amount
                print("Donation updated successfully!")

            except ValueError:
                print("Invalid amount entered.")

            return

    print("Donor not found.")


#DeactivateDonor
def deactivate_donor():
    name = input("Enter donor name to deactivate: ").strip()

    for donor in donors:
        if donor.name.lower() == name.lower():
            donor.active = False
            print(f"Donor {donor.name} has been deactivated.")
            return

    print("Donor not found.")


#SetGoal
def set_goal():
    global donation_goal

    try:
        donation_goal = float(input("Enter donation goal amount: "))

        if donation_goal <= 0:
            print("Goal must be greater than zero.")
            return

        print(f"Donation goal set to ${donation_goal:.2f}")

    except ValueError:
        print("Invalid amount entered.")


#MonthlyReport
def monthly_report():
    try:
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year: "))

    except ValueError:
        print("Invalid month or year.")
        return

    print(f"\n=== Monthly Report for {month}/{year} ===")

    total = 0
    donation_count = 0

    for donor in donors:
        if donor.date.month == month and donor.date.year == year:
            donor.display()
            total += donor.amount
            donation_count += 1

    print("\n=== Report Summary ===")
    print(f"Number of Donations: {donation_count}")
    print(f"Total Donations: ${total:.2f}")

    if donation_count > 0:
        print(f"Average Donation: ${total / donation_count:.2f}")

    if donation_goal is not None:
        print(f"\nGoal Amount: ${donation_goal:.2f}")

        if total >= donation_goal:
            print("Congratulations! Goal Achieved!")
        else:
            remaining = donation_goal - total
            print(f"Amount Remaining: ${remaining:.2f}")


#Main Program
while True:
    show_menu()

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        add_donor()

    elif choice == "2":
        list_donors()

    elif choice == "3":
        search_donation_by_donor()

    elif choice == "4":
        edit_donation_by_donor()

    elif choice == "5":
        deactivate_donor()

    elif choice == "6":
        set_goal()

    elif choice == "7":
        monthly_report()

    elif choice == "8":
        print("Thank you for using the Donations for the Organization App!")
        break

    else:
        print("Invalid selection. Please choose 1-8.")