from library import Library
from books.novel import Novel
from books.textbook import Textbook
from readers.student import Student
from readers.adult import Adult


def main():
    library = Library("Central Library")

    while True:
        command = input("Enter a command:")

        if command == "End" :
            break

        parts = command.split()
        if not parts:
            continue

        action = parts[0]

        if action == "AddBook":
            book_type, title = parts[1], parts[2]

            if book_type == "Novel":
                library.add_book(Novel(title))
            elif book_type == "Textbook":
                library.add_book(Textbook(title))
        elif action == "AddReader":
            reader_type, name, age = parts[1], parts[2], int(parts[3])
            if reader_type == "Student":
                library.add_reader(Adult(name,age))
        elif action == "Borrow":
            name, title = parts[1], parts[2]
            result = library.borrow_book(name, title)
            print(result)

        elif action == "Statistics":
            print(library.get_statistics())

if __name__ == "__main__":
    main()

