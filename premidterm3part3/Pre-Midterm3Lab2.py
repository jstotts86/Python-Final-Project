class LibraryMember:

    def __init__(self, member_id, name,
                 membership, year, books):

        self.member_id = member_id
        self.name = name
        self.membership = membership
        self.year = year
        self.books = books.copy()

    def display_info(self):

        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Membership:", self.membership)
        print("Year Joined:", self.year)

        print("Borrowed Books:")

        for book, days in self.books.items():
            print(" ", book, ":", days, "days")

    def calculate_average_days(self):

        total_days = 0

        for days in self.books.values():
            total_days += days

        average = total_days / len(self.books)

        return average

m1 = LibraryMember(
    "M101", "Alice", "Student", 2023,
    {
        "Python Basics": 14,
        "Database Systems": 21,
        "Artificial Intelligence": 7
    }
)

m2 = LibraryMember(
    "M102", "Bob", "Regular", 2022,
    {
        "Python Basics": 10,
        "Computer Networks": 20
    }
)

m3 = LibraryMember(
    "M103", "Charlie", "Student", 2024,
    {
        "Python Basics": 12,
        "Database Systems": 18,
        "Artificial Intelligence": 15
    }
)

m4 = LibraryMember(
    "M104", "David", "Regular", 2021,
    {
        "Computer Networks": 14,
        "Database Systems": 28
    }
)

m5 = LibraryMember(
    "M105", "Emma", "Premium", 2023,
    {
        "Python Basics": 21,
        "Artificial Intelligence": 14,
        "Computer Networks": 7
    }
)

members = {
    "M101": m1,
    "M102": m2,
    "M103": m3,
    "M104": m4,
    "M105": m5
}

print("===== ALL LIBRARY MEMBERS =====")

for member in members.values():
    member.display_info()
    print()

print("Total Members:", len(members))

print("\n===== AVERAGE BORROWING DAYS =====")

for member in members.values():
    average = member.calculate_average_days()
    print(f"{member.name} Average: {average:.2f} days")

print("\n===== MEMBER SEARCH =====")

search_id = input("Enter Member ID: ").strip()

if search_id in members:
    print("\nMember Found!\n")
    members[search_id].display_info()
else:
    print("\nMember not found.")

print("\n===== BOOK SEARCH =====")

book_title = input("Enter Book Title: ").strip()

count = 0

print(f"\nMembers who borrowed {book_title}:\n")

for member in members.values():

    if book_title in member.books:
        print(member.name)
        count += 1

if count > 0:
    print("\nTotal Members:", count)
else:
    print(f"No members borrowed {book_title}.")