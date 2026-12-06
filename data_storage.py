import sqlite3
import datetime


class DataManage:
    """ database setup """

    def __init__(self, db_name="books.db"):
        # file name
        self.db_name = db_name

    def connect(self):
        # connect database file
        con = sqlite3.connect(self.db_name)
        # enable foreign key enforcement
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def create_table(self):
        # create table
        con = self.connect()
        cur = con.cursor()

        try:
            # create author table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS author(
                    author_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL
                )
            """)
            # create book table with author_id
            cur.execute("""
                CREATE TABLE IF NOT EXISTS book(
                    book_id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    author_id INTEGER NOT NULL,
                    genre TEXT, year INTEGER,
                    language TEXT,
                    average_rating FLOAT,
                    personal_rating INTEGER,
                    status TEXT DEFAULT 'Want to read',

                    FOREIGN KEY (author_id) REFERENCES author(author_id)
                )
            """)

            # save data
            con.commit()
        finally:
            # close connection
            con.close()

    def valid_book(self, book):
        # check valid book title
        book.title = book.title.strip()
        if not book.title:
            raise ValueError("Book title cannot be empty.")
        # check valid book author
        book.author = book.author.strip()
        if not book.author:
            raise ValueError("Book author cannot be empty.")

        # valid personal rating
        if book.personal_rating != None:
            if not isinstance(book.personal_rating, (int, float)):
                raise ValueError("Rating must be a number.")
            if not 1 <= book.personal_rating <= 5:
                raise ValueError("Rating must be between 1 and 5.")

        # valid average rating
        if book.average_rating is not None:
            if not isinstance(book.average_rating, (int, float)):
                raise ValueError("Rating must be a number.")
            if not 0 <= book.average_rating <= 5:
                raise ValueError("Rating must be between 1 and 5.")

            book.average_rating = round(book.average_rating, 2)

        # valid publication year
        if book.year is not None:
            if type(book.year) != int:
                raise ValueError("Year must be an integer.")
            if not 0 < book.year <= datetime.date.today().year:
                raise ValueError("Invalid year.")

        # valid status
        valid_status = ["Want to read", "Reading", "Finished"]
        if book.status not in valid_status:
            raise ValueError("Invalid status.")

    def book_exist(self, title, author_id):
        # check if book already exist
        con = self.connect()
        cur = con.cursor()

        try:
            cur.execute("""
                SELECT book_id
                FROM book
                WHERE title=? COLLATE NOCASE
                AND author_id=?
            """, (title, author_id))

            result = cur.fetchone()

            return result != None

        finally:
            con.close()

    def add_author(self, name):
        # add author
        con = self.connect()
        cur = con.cursor()

        try:
            name = name.strip()

            if not name:
                raise ValueError("Book author cannot be empty.")

            # check if author exist
            cur.execute(
                """SELECT author_id FROM author WHERE name=? COLLATE NOCASE""", (name,))

            # fetch the resulting row
            author = cur.fetchone()

            # return author_id
            if author is not None:
                return author[0]

            # add author if not exist
            cur.execute(
                """INSERT INTO author (name) VALUES (?)""", (name,))

            # save data
            con.commit()

            # return the new author id added
            return cur.lastrowid

        finally:
            # close connection
            con.close()

    def add_book(self, book):
        # add book
        con = self.connect()
        cur = con.cursor()

        # check for valid book entry
        self.valid_book(book)

        # connect with author list
        author_id = self.add_author(book.author)

        # check if book already exist in the library
        if self.book_exist(book.title, author_id):
            raise ValueError("This book already exist in library.")

        try:

            cur.execute("""
                INSERT INTO book (
                    title,
                    author_id,
                    genre,
                    year,
                    language,
                    average_rating,
                    personal_rating,
                    status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                book.title,
                author_id,
                book.genre,
                book.year,
                book.language,
                book.average_rating,
                book.personal_rating,
                book.status
            ))

            # save
            con.commit()

            return cur.lastrowid

        finally:
            con.close()

    def get_books(self):
        # get entire collection
        con = self.connect()
        cur = con.cursor()

        try:
            # select book
            cur.execute("""
                SELECT
                    book.book_id,
                    book.title,
                    author.name,
                    book.genre,
                    book.year,
                    book.language,
                    book.average_rating,
                    book.personal_rating,
                    book.status
                FROM book
                JOIN author
                ON book.author_id = author.author_id
            """)

            return cur.fetchall()
        finally:
            con.close()

    def get_book(self, book_id):
        # get one book
        con = self.connect()
        cur = con.cursor()

        try:
            cur.execute("""
                SELECT
                    book.book_id,
                    book.title,
                    author.name,
                    book.genre,
                    book.year,
                    book.language,
                    book.average_rating,
                    book.personal_rating,
                    book.status
                FROM book
                JOIN author
                ON book.author_id = author.author_id
                WHERE book_id=?
            """, (book_id,))

            return cur.fetchone()
        finally:
            con.close()

    def update_book(self, book_id, book):
        # update info
        con = self.connect()
        cur = con.cursor()

        self.valid_book(book)

        author_id = self.add_author(book.author)

        try:
            cur.execute("""
                UPDATE book
                    Set title = ?,
                    author_id = ?,
                    genre = ?,
                    year = ?,
                    language = ?,
                    average_rating = ?,
                    personal_rating = ?,
                    status = ?
                WHERE book_id = ?
            """, (
                book.title,
                author_id,
                book.genre,
                book.year,
                book.language,
                book.average_rating,
                book.personal_rating,
                book.status,
                book_id
            ))

            con.commit()

            return cur.rowcount

        finally:
            con.close()

    def delete_book(self, book_id):
        # delete info
        con = self.connect()
        cur = con.cursor()

        try:
            cur.execute("""
                DELETE FROM book WHERE book_id = ?
            """, (book_id,))

            con.commit()

            return cur.rowcount
        finally:
            con.close()


if __name__ == "__main__":
    pass
