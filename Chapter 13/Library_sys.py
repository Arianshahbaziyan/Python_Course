class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"'{self.title}' borrowed.")
        else:
            print(f"'{self.title}' is not available.")

    def return_book(self):
        self.is_borrowed = False
        print(f"'{self.title}' returned.")


class Member:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.borrow()
            self.books.append(book)
        else:
            print("Sorry, this book is already borrowed.")

    def return_book(self, book):
        if book in self.books:
            book.return_book()
            self.books.remove(book)


book1 = Book("1984", "George Orwell")
book2 = Book("Python Basics", "John Doe")

member = Member("Arian")
member.borrow_book(book1)
member.borrow_book(book2)
member.return_book(book1)
