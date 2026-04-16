'''
Basic Library Management System using OOP and file handling.
Supports: borrow, return, search, and add book.
'''

import csv, os

class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id   = book_id
        self.title     = title
        self.author    = author
        self.available = available


class Library:
    def __init__(self, filename="books.csv"):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.filename = os.path.join(script_dir, filename)
        self.books    = []
        self._load()

    def _load(self):
        try:
            with open(self.filename, "r") as f:
                for row in csv.DictReader(f):
                    self.books.append(
                        Book(row["book_id"], row["title"], row["author"],
                             row["available"] == "True"))
        except FileNotFoundError:
            self._save()

    def _save(self):
        with open(self.filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["book_id", "title", "author", "available"])
            writer.writeheader()
            for b in self.books:
                writer.writerow({
                    "book_id": b.book_id,
                    "title": b.title,
                    "author": b.author,
                    "available": b.available
                })

    def search(self, title):
        for b in self.books:
            if title.lower() in b.title.lower():
                status = "Available" if b.available else "Borrowed"
                print(f"Found: [{b.book_id}] {b.title} by {b.author} — {status}")
                return
        print("Book not found.")

    def borrow(self, title):
        for b in self.books:
            if title.lower() in b.title.lower():
                if b.available:
                    b.available = False
                    self._save()
                    print(f"You borrowed '{b.title}'.")
                else:
                    print("Book is already borrowed.")
                return
        print("Book not found.")

    def return_book(self, title):
        for b in self.books:
            if title.lower() in b.title.lower():
                b.available = True
                self._save()
                print(f"'{b.title}' returned successfully.")
                return
        print("Book not found.")

    def add_book(self, book_id, title, author):
        self.books.append(Book(book_id, title, author))
        self._save()
        print(f"Book '{title}' added.")


# Main Program
lib = Library()

while True:
    print("\n1.Search  2.Borrow  3.Return  4.Add Book  5.Exit")
    ch = input("Choice: ")

    if ch == "1":
        lib.search(input("Enter title: "))
    elif ch == "2":
        lib.borrow(input("Enter title: "))
    elif ch == "3":
        lib.return_book(input("Enter title: "))
    elif ch == "4":
        book_id = input("Book ID: ")
        title   = input("Title: ")
        author  = input("Author: ")
        lib.add_book(book_id, title, author)
    elif ch == "5":
        break
    else:
        print("Invalid choice. Try again.")