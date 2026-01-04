from abc import ABC, abstractmethod

class Reader(ABC):
    def __init__(self, name, age):
        if not name:
            raise ValueError("Reader name cannot be empty.")
        self._name = name
        self._age = age
        self._borrowed_books = []

    @abstractmethod
    def can_borrow(self):
        pass
