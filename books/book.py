from abc import ABC, abstractmethod

class Book(ABC):
    def __init__(self, title, pages):
        if not title:
            raise ValueError("Title cannot be empty. ")
        if pages <= 0:
            raise ValueError("Pages must be positive. ")
        self._title = title
        self._pages = pages


    @abstractmethod
    def get_type(self):
         """" Return the type of the book (eg., 'Novel', 'Textbook')"""
         pass


