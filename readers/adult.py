from readers.reader import Reader

class Adult(Reader):
    def __init__(self, name, age):
        super().__init__(name, age)


    def can_borrow(self):
        if len(self._borrowed_books) < 5:
            return True
        else:
            return False