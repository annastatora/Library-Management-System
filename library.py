from books.novel import Novel
from books.textbook import Textbook
from readers.student import Student
from readers.adult import Adult

class Library:
    def __init__(self, name):
        self._name = name
        self._books = []
        self._readers = []

    def add_book(self, book):
        self._books.append(book)

    def add_reader(self, reader):
        self._readers.append(reader)

    def borrow_book(self, reader_name, book_title):
       book = next((b for b in self._books if b._title == book_title), None)
       if not book:
           return "Book not found."

       reader = next((r for r in self._readers if r._name == reader_name), None)
       if not reader:
           return "Reader not found. "

       if not reader.can_borrow():
           return "Reader cannot borrow more books."

       self._books.remove(book)
       reader._borrowed_books.append(book)
       return "Book borrowed successfully"

    def get_statistics(self):
        stats = f"Library: {self._name}\n"
        stats += f"Books count: {len(self._books)}\n"

        if self._readers:
            reader_names = ", " .join(reader._name for reader in self._readers)
            stats += f"Readers: {reader_names}"
        else:
            stats += "Readers: none"
        return stats