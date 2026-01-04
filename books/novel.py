from books.book import Book

class Novel(Book):
    def __init__(self, title):
        super().__init__(title, pages = 300)


    def get_type(self):
        return "Novel"