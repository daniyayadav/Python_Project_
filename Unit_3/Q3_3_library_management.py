# Name: Daniya Yadav
# Roll Number: RU-25-10441

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14
    max_books = 3

    def __init__(self):
        self.books, self.members, self.logs = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, query):
        return [b for b in self.books.values()
                if query.lower() in b.title.lower() or query.lower() in b.author.lower()]

    def issue(self, member_id, isbn):
        member, book = self.members[member_id], self.books[isbn]
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= self.max_books: raise ValueError("Borrowing limit reached.")
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed[isbn] = due
        book.available = False
        self.logs.append(f"{date.today()}: {member.name} borrowed {book.title}; due {due}")

    def return_book(self, member_id, isbn):
        member, book = self.members[member_id], self.books[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed the book.")
        due = member.borrowed.pop(isbn)
        late_days = max(0, (date.today() - due).days)
        fine = late_days * 5
        member.fine_balance += fine
        book.available = True
        self.logs.append(f"{date.today()}: {member.name} returned {book.title}; fine Rs. {fine}")

def main():
    library = Library()
    library.add_book(Book("1234567890", "Python Basics", "A. Author"))
    library.add_book(Book("1234567890123", "Data Science", "B. Writer"))
    library.add_member(Member("M01", "Daniya"))
    while True:
        print("\\n1 Search 2 List books 3 Issue 4 Return 5 Logs 0 Exit")
        choice = input("Choice: ")
        try:
            if choice == "0": break
            elif choice == "1":
                for b in library.search(input("Title/author: ")):
                    print(b.isbn, b.title, b.author, "Available" if b.available else "Issued")
            elif choice == "2":
                for b in library.books.values():
                    print(b.isbn, b.title, b.author, "Available" if b.available else "Issued")
            elif choice == "3":
                library.issue(input("Member ID: "), input("ISBN: "))
                print("Book issued.")
            elif choice == "4":
                library.return_book(input("Member ID: "), input("ISBN: "))
                print("Book returned.")
            elif choice == "5":
                print("\\n".join(library.logs) or "No transactions.")
            else: print("Invalid choice.")
        except (KeyError, ValueError) as error:
            print("Request could not be completed:", error)

if __name__ == "__main__":
    main()
