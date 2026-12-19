# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 3 | Question: 3.3
from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []
        self.fine_balance = 0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN. Use 10 or 13 digits.")
            return
        self.books.append(book)

    def issue(self, member, book):
        if not book.available:
            print("Book is unavailable.")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached.")
        else:
            book.available = False
            member.borrowed.append((book, date.today()))
            self.log.append(f"Issued {book.title} to {member.name}")
            print("Book issued successfully.")

    def return_book(self, member, title):
        for item in member.borrowed:
            book, issue_date = item
            if book.title.lower() == title.lower():
                days = (date.today() - issue_date).days
                fine = max(0, days - self.default_loan_days) * 2
                member.fine_balance += fine
                member.borrowed.remove(item)
                book.available = True
                self.log.append(f"Returned {book.title}; fine Rs.{fine}")
                print("Book returned. Fine: Rs.", fine)
                return
        print("This member has not borrowed that book.")

    def search(self, keyword):
        found = [b for b in self.books
                 if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower()]
        for book in found:
            print(book.title, "|", book.author, "|",
                  "Available" if book.available else "Issued")
        if not found:
            print("No matching book found.")

library = Library()
library.add_book(Book("1234567890", "Python Basics", "John Smith"))
library.add_book(Book("1234567890123", "Data Science", "A. Kumar"))
member = Member("M101", "Satyam")
library.members.append(member)

while True:
    print("\n1.Search 2.Issue 3.Return 4.Show fine 5.Exit")
    choice = input("Choose: ")
    if choice == "1":
        library.search(input("Enter title or author: "))
    elif choice == "2":
        title = input("Book title: ").lower()
        book = next((b for b in library.books if b.title.lower() == title), None)
        if book: library.issue(member, book)
        else: print("Book not found.")
    elif choice == "3":
        library.return_book(member, input("Book title: "))
    elif choice == "4":
        print("Fine balance: Rs.", member.fine_balance)
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
print("Transaction log:", library.log)
