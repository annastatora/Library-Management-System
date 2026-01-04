from books.book import Book

class Textbook(Book):
    def __init__(self, title):
        super().__init__(title, pages = 150)

    def get_type(self):
        return "Textbook"