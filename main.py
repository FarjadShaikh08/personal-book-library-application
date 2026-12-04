import tkinter as tk

from library_gui import LibraryWindow
from open_library import search_books
from data_storage import DataManage
from book import Book


class Library:
    """GUI-only placeholder for the library service."""

    def __init__(self):
        self.db = DataManage()
        self.db.create_table()

    def list_books(self):
        return [ # TEST LIBRARY
            {"id": 1, "title": "Mistborn", "author": "Brandon Sanderson", "status": "Finished", "online_rating": 4.5, "rating": 5}, {"id": 2, "title": "Hunger Games", "author": "Suzanne Collins", "status": "Reading", "online_rating": 4.3, "rating": 4},  {"id": 3, "title": "Silent Patient", "author": "Alex Michaelides", "status": "Want to read", "online_rating": 4.1, "rating": "Unrated"}, {"id": 4, "title": "The Hobbit", "author": "J.R.R. Tolkien", "status": "Want to read", "online_rating": 4.6, "rating": "Unrated"},
        ]

    def search_catalog(self, query):
        return search_books(query)

    def add_book(self, book_id, status, rating):
        pass

    def update_book(self, book_id, status, rating):
        pass

    def delete_book(self, book_id):
        self.db.delete_book(book_id)


def main():
    root = tk.Tk()

    library = Library()
    LibraryWindow(root, library)

    root.mainloop()


if __name__ == "__main__":
    main()
