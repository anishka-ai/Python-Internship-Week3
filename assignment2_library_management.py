class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"'{book.title}' added successfully.")

    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_issued:
                    print("Book is currently issued. Cannot remove it.")
                else:
                    self.books.remove(book)
                    print(f"'{title}' removed successfully.")
                return

        print("Book not found!")

    def issue_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_issued:
                    book.is_issued = True
                    print(f"'{title}' issued successfully.")
                else:
                    print("Book is already issued!")
                return

        print("Book not found!")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_issued:
                    book.is_issued = False
                    print(f"'{title}' returned successfully.")
                else:
                    print("This book was not issued!")
                return

        print("Book not found!")

    def display_books(self):
        print("\n--- Library Books ---")

        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            status = "Issued" if book.is_issued else "Available"
            print(f"Title: {book.title} | Author: {book.author} | Status: {status}")


# Creating Library object
library = Library()

# Adding books
book1 = Book("Python Programming", "Guido van Rossum")
book2 = Book("Java Programming", "James Gosling")

library.add_book(book1)
library.add_book(book2)

# Display books
library.display_books()

# Issue and return book
library.issue_book("Python Programming")
library.return_book("Python Programming")

# Remove book
library.remove_book("Java Programming")

# Final book list
library.display_books()