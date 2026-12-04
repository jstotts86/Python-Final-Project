# ==================================================
# Donation Management System
# Created By: Joshua Stotts
#
# Purpose:
# Track donations, manage donors, distribute funds,
# generate reports, save data, and export CSV files.
# ==================================================

import json          # Used for saving/loading data
import csv           # Used for exporting reports
import datetime      # Used for recording dates

class DonationSystem:

    # ==============================================
    # Constructor
    # Initializes organization information
    # Loads saved data from JSON file
    # ==============================================

    def __init__(self, organization):
        self.organization = organization
        self.total_donations = 0
        self.distributions = {}
        self.donors = []

        self.load_data()

# ==============================================
# Add Donation
#
# Collects donation information from the user
# Creates a donation record
# Updates total donations
# Generates a receipt
# Saves information to the JSON file
# ==============================================

    def add_donation(self):

        donor_name = input("Donor Name: ")

        try:
            amount = float(input("Donation Amount: $"))

            if amount <= 0:
                print("Donation amount must be greater than zero.")
                return

        except ValueError:
            print("Invalid donation amount.")
            return

        donation_record = {
            "name": donor_name,
            "amount": amount,
            "date": str(datetime.date.today())
        }

        self.donors.append(donation_record)
        self.total_donations += amount

        receipt_number = len(self.donors)

        print("\n=== DONATION RECEIPT ===")
        print(f"Receipt #: {receipt_number}")
        print(f"Donor: {donor_name}")
        print(f"Amount: ${amount:.2f}")
        print(f"Date: {datetime.date.today()}")
        print("========================")

        self.save_data()

# ==============================================
# Distribute Funds
#
# Sends available donation money to a cause
# Checks for sufficient funds
# Tracks distributions
# Updates available balance
# ==============================================

    def distribute(self):

        cause = input("Enter Cause Name: ")

        try:
            amount = float(
                input("Distribution Amount: $")
            )

        except ValueError:
            print("Invalid amount.")
            return

        if amount > self.total_donations:
            print("Insufficient funds.")
            return

        self.total_donations -= amount

        self.distributions[cause] = (
            self.distributions.get(cause, 0)
            + amount
        )

        print(
            f"${amount:.2f} distributed to {cause}"
        )

        self.save_data()

        # ==============================================
# Monthly Report
#
# Displays all donations for a selected
# month and year
# Calculates total donations received
# during that time period
# ==============================================

    def monthly_report(self):

        try:
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))

        except ValueError:
            print("Invalid month or year.")
            return

        monthly_total = 0

        print(f"\nMONTHLY REPORT {month}/{year}")
        print("-" * 40)

        for donor in self.donors:

            donation_date = (
                datetime.datetime.strptime(
                    donor["date"],
                    "%Y-%m-%d"
                )
            )

            if (
                donation_date.month == month
                and donation_date.year == year
            ):

                print(
                    f"{donor['name']} "
                    f"donated "
                    f"${donor['amount']:.2f}"
                )

                monthly_total += donor["amount"]

        print("-" * 40)
        print(
            f"Monthly Total: "
            f"${monthly_total:.2f}"
        )

# ==============================================
# Find Donor
#
# Searches donor records using a donor's name
# Displays their donation information
# ==============================================

    def find_donor(self):

        name = input(
            "Enter donor name to search: "
        )

        found = False

        for donor in self.donors:

            if (
                donor["name"].lower()
                == name.lower()
            ):

                print("\nDonor Found")
                print(
                    f"Name: {donor['name']}"
                )
                print(
                    f"Donation: "
                    f"${donor['amount']:.2f}"
                )
                print(
                    f"Date: {donor['date']}"
                )

                found = True

        if not found:
            print("Donor not found.")

# ==============================================
# Top Donor
#
# Finds and displays the highest donor
# in the system
# ==============================================

    def top_donor(self):

        if not self.donors:
            print("No donor records.")
            return

        highest = max(
            self.donors,
            key=lambda donor: donor["amount"]
        )

        print("\nTOP DONOR")
        print(
            f"{highest['name']} "
            f"donated "
            f"${highest['amount']:.2f}"
        )

# ==============================================
# Donation Statistics
#
# Calculates and displays:
# - Total Donations
# - Available Funds
# - Number of Donations
# - Average Donation
# ==============================================

    def statistics(self):

        if not self.donors:
            print("No donation data.")
            return

        donation_count = len(self.donors)

        total = sum(
            donor["amount"]
            for donor in self.donors
        )

        average = total / donation_count

        print("\nDONATION STATISTICS")
        print(
            f"Organization: "
            f"{self.organization}"
        )
        print(
            f"Total Donations: "
            f"${total:.2f}"
        )
        print(
            f"Available Funds: "
            f"${self.total_donations:.2f}"
        )
        print(
            f"Number of Donations: "
            f"{donation_count}"
        )
        print(
            f"Average Donation: "
            f"${average:.2f}"
        )

# ==============================================
# View Distributions
#
# Displays all recorded distributions
# and the amount sent to each cause
# ==============================================

    def display_distributions(self):

        print("\nDISTRIBUTIONS")

        if not self.distributions:
            print(
                "No distributions recorded."
            )
            return

        for cause, amount in (
            self.distributions.items()
        ):
            print(
                f"{cause}: "
                f"${amount:.2f}"
            )

# ==============================================
# Export CSV Report
#
# Creates an Excel-compatible CSV file
# containing donation records and totals
# ==============================================

    def export_csv_report(self):

        if not self.donors:
            print("No donor data to export.")
            return

        filename = "donation_report.csv"

        with open(
            filename,
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow(
                [
                    "Donor Name",
                    "Amount",
                    "Date"
                ]
            )

            for donor in self.donors:

                writer.writerow(
                    [
                        donor["name"],
                        donor["amount"],
                        donor["date"]
                    ]
                )

            writer.writerow([])

            writer.writerow(
                [
                    "Total Donations",
                    f"${self.total_donations:.2f}"
                ]
            )

        print(
            f"CSV report exported "
            f"successfully as "
            f"'{filename}'"
        )

# ==============================================
# Save Data
#
# Saves donor information, distributions,
# and donation totals into donations.json
# ==============================================

    def save_data(self):

        data = {
            "total_donations":
                self.total_donations,
            "donors":
                self.donors,
            "distributions":
                self.distributions
        }

        with open(
            "donations.json",
            "w"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

# ==============================================
# Load Data
#
# Loads previously saved donation data
# from donations.json when the program starts
# ==============================================

    def load_data(self):

        try:

            with open(
                "donations.json",
                "r"
            ) as file:

                data = json.load(file)

                self.total_donations = (
                    data["total_donations"]
                )

                self.donors = (
                    data["donors"]
                )

                self.distributions = (
                    data["distributions"]
                )

        except FileNotFoundError:

            self.total_donations = 0
            self.donors = []
            self.distributions = {}

# ==============================================
# Main Menu
#
# Provides user navigation through the system
# Calls functions based on user selection
# Continues running until Exit is selected
# ==============================================

    def menu(self):

        while True:

            print("\n")
            print("=" * 40)
            print(self.organization)
            print("=" * 40)

            print("1. Add Donation")
            print("2. Distribute Funds")
            print("3. Monthly Report")
            print("4. Find Donor")
            print("5. Top Donor")
            print("6. Donation Statistics")
            print("7. View Distributions")
            print("8. Export CSV Report")
            print("9. Exit")

            choice = input(
                "\nEnter choice: "
            )

            if choice == "1":
                self.add_donation()

            elif choice == "2":
                self.distribute()

            elif choice == "3":
                self.monthly_report()

            elif choice == "4":
                self.find_donor()

            elif choice == "5":
                self.top_donor()

            elif choice == "6":
                self.statistics()

            elif choice == "7":
                self.display_distributions()

            elif choice == "8":
                self.export_csv_report()

            elif choice == "9":

                print(
                    "Thank you for using "
                    "the Donation System."
                )

                break

            else:
                print("Invalid choice.")

# ==============================================
# Create Donation System Object
# ==============================================

system = DonationSystem(
    "Helping Hands"
)

# ==============================================
# Launch Main Menu
# ==============================================

system.menu()