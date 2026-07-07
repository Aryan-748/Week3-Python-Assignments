# Library Management System (OOP)

class Library:
    def __init__(self):
        self.books = [
            "Python Programming",
            "Data Structures",
            "Machine Learning",
            "Artificial Intelligence"
        ]
        self.issued_books = []

    def display_books(self):
        print("\nAvailable Books:")
        if len(self.books) == 0:
            print("No books available.")
        else:
            for i, book in enumerate(self.books, start=1):
                print(f"{i}. {book}")

    def add_book(self):
        book = input("Enter book name to add: ")
        self.books.append(book)
        print(f'"{book}" added successfully.')

    def remove_book(self):
        book = input("Enter book name to remove: ")

        if book in self.books:
            self.books.remove(book)
            print(f'"{book}" removed successfully.')
        else:
            print("Book not found.")

    def issue_book(self):
        book = input("Enter book name to issue: ")

        if book in self.books:
            self.books.remove(book)
            self.issued_books.append(book)
            print(f'"{book}" issued successfully.')
        else:
            print("Book is not available.")

    def return_book(self):
        book = input("Enter book name to return: ")

        if book in self.issued_books:
            self.issued_books.remove(book)
            self.books.append(book)
            print(f'"{book}" returned successfully.')
        else:
            print("This book was not issued.")

library = Library()

while True:
    print("\n========== Library Management ==========")
    print("1. Display Books")
    print("2. Add Book")
    print("3. Remove Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.display_books()

    elif choice == "2":
        library.add_book()

    elif choice == "3":
        library.remove_book()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")