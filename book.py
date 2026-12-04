class Book:
    """ book attributes """

    def __init__(self, title, author, genre=None, year=None, language=None, average_rating=None,
                 personal_rating=None, status="Want to read"):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.language = language
        self.average_rating = average_rating
        self.personal_rating = personal_rating
        self.status = status


if __name__ == "__main__":
    pass
