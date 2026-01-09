📚 Library System (Python OOP Project)
📖 Description

This project is a simple Library Management System implemented in Python using Object-Oriented Programming (OOP) principles.

The system allows:

Managing different types of books

Managing different types of readers

Borrowing books with rules

Viewing library statistics

The project demonstrates:

Abstract classes

Inheritance

Encapsulation

Basic business logic

Clean project structure

🧱 Project Structure
library-system/
│
├── books/
│   ├── __init__.py
│   ├── book.py
│   ├── novel.py
│   └── textbook.py
│
├── readers/
│   ├── __init__.py
│   ├── reader.py
│   ├── student.py
│   └── adult.py
│
├── library.py
├── main.py
└── README.md

🧠 OOP Design
📘 Books

Book (abstract class)

Novel

Fixed pages: 300

Textbook

Fixed pages: 150

👤 Readers

Reader (abstract class)

Student

Can borrow up to 2 books

Adult

Can borrow up to 5 books

🏛️ Library

Stores books and readers

Handles borrowing logic

Displays statistics

⌨️ Supported Commands
➕ Add a Book
AddBook Novel TheHobbit
AddBook Textbook Math

➕ Add a Reader
AddReader Student Ivan 16
AddReader Adult Maria 34

📖 Borrow a Book
Borrow Ivan TheHobbit

📊 Show Statistics
Statistics

❌ End Program
End


⚠️ Note:
All names and titles must be single words.

▶️ How to Run the Project

Make sure you are in the project root directory.

Run the program:

python main.py


Enter commands in the console.

🧪 Example Session
AddBook Novel TheHobbit
AddReader Student Ivan 16
Borrow Ivan TheHobbit
Statistics
End


Output:

Book borrowed successfully
Library: Central Library
Books count: 0
Readers: Ivan

🛠️ Technologies Used

Python 3

Object-Oriented Programming (OOP)

abc module (Abstract Base Classes)

🚀 Possible Improvements (Bonus)

Return books

Save/load data from a file

Unit tests

Support multi-word titles

👨‍💻 Author

Created as a Python OOP assignment project.
