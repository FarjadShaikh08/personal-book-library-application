import tkinter as tk

from library_gui import LibraryWindow
from open_library import search_books
from data_storage import DataManage
from book import Book
from tkinter import messagebox


class Library:
    """GUI-only placeholder for the library service."""

    def __init__(self):
        # create data file
        self.db = DataManage()
        self.db.create_table()

    def list_books(self):
        # show full book list
        books = []

        for row in self.db.get_books():
            book_id = row[0]
            title = row[1]
            author = row[2]
            online_rating = row[6]
            rating = row[7]
            # change number from float to integer
            if isinstance(rating, float):
                rating = int(rating)
            status = row[8]

            books.append({
                "id": book_id,
                "title": title,
                "author": author,
                "status": status,
                "online_rating": online_rating,
                "rating": rating
            })

        return books

    def search_catalog(self, query):
        return search_books(query)

    def add_book(self, catalog_book, status, rating):
        # add new book to list
        online_rating = catalog_book.get("online_rating")
        book = Book(
            title=catalog_book["title"],
            author=catalog_book["author"],
            average_rating=online_rating,
            personal_rating=rating,
            status=status,
        )
        
        try:
            self.db.add_book(book)
        except ValueError as error:
            # show error message when book added exists
            messagebox.showerror(
                error, "This book already exists in library.")

    def update_book(self, book_id, status, rating):
        # update information for existing book
        row = self.db.get_book(book_id)

        book = Book(
            title=row[1],
            author=row[2],
            average_rating=row[6],
            personal_rating=rating,
            status=status
        )

        self.db.update_book(book_id, book)

    def delete_book(self, book_id):
        # delete book for list
        self.db.delete_book(book_id)


def main():
    root = tk.Tk()

    library = Library()
    LibraryWindow(root, library)

    root.mainloop()


if __name__ == "__main__":
    main()
