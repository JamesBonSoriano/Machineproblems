# 1. Create a Book class (Encapsulation)
class Book:
    def __init__(self, title, author):
        # Private attributes
        self.__title = title
        self.__author = author
        self.__available = True

    def borrow_book(self):
        self.__available = False

    def return_book(self):
        self.__available = True

    def is_available(self):
        return self.__available

    def display_info(self):
        status = "Available" if self.__available else "Borrowed"
        print(f"Title: '{self.__title}', Author: {self.__author} [{status}]")

    # Helper method to get the title for printing in other classes
    def get_title(self):
        return self.__title


# 2. Create a base class LibraryUser
class LibraryUser:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        # Private attribute for borrowed books
        self.__borrowed_books = []

    # Getter to allow subclasses to access the private list safely
    def get_borrowed_books(self):
        return self.__borrowed_books

    def borrow(self, book):
        # Base borrowing rule: Max 3 books
        if len(self.__borrowed_books) < 3:
            if book.is_available():
                book.borrow_book()
                self.__borrowed_books.append(book)
                print(f"{self.name} successfully borrowed '{book.get_title()}'.")
            else:
                print(f"Sorry, '{book.get_title()}' is currently not available.")
        else:
            print(f"{self.name} has reached the borrowing limit of 3 books.")

    def return_book(self, book):
        if book in self.__borrowed_books:
            book.return_book()
            self.__borrowed_books.remove(book)
            print(f"{self.name} returned '{book.get_title()}'.")
        else:
            print(f"{self.name} does not have '{book.get_title()}'.")

    def list_books(self):
        print(f"\nBooks currently borrowed by {self.name}:")
        if not self.__borrowed_books:
            print("  - None")
        else:
            for book in self.__borrowed_books:
                print(f"  - {book.get_title()}")


# 3. Inheritance (Subclasses for different users)
class StudentUser(LibraryUser):
    def __init__(self, name, user_id):
        super().__init__(name, user_id)
        # Inherits the borrow method from LibraryUser (Max 3 books)


class TeacherUser(LibraryUser):
    def __init__(self, name, user_id):
        super().__init__(name, user_id)

    # Polymorphism: Overriding the borrow method
    def borrow(self, book):
        # Borrowing rule: Max 5 books
        if len(self.get_borrowed_books()) < 5:
            if book.is_available():
                book.borrow_book()
                self.get_borrowed_books().append(book)
                print(f"Teacher {self.name} successfully borrowed '{book.get_title()}'.")
            else:
                print(f"Sorry, '{book.get_title()}' is currently not available.")
        else:
            print(f"Teacher {self.name} has reached the borrowing limit of 5 books.")


# 4. Create a Library class (Composition)
class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added book to library: '{book.get_title()}'")

    def add_user(self, user):
        self.users.append(user)
        print(f"Added user to library: {user.name} ({type(user).__name__})")

    def show_all_books(self):
        print("\n--- All Books in Library ---")
        for book in self.books:
            book.display_info()

    def show_all_users(self):
        print("\n--- All Registered Users ---")
        for user in self.users:
            print(f"User: {user.name} | ID: {user.user_id}")


# --- Testing the System ---
if __name__ == "__main__":
    print("\n\n--- EXERCISE 2: LIBRARY MANAGEMENT SYSTEM ---")

    # Instantiate the Library
    my_library = Library()

    # Create books
    book1 = Book("1984", "George Orwell")
    book2 = Book("To Kill a Mockingbird", "Harper Lee")
    book3 = Book("The Great Gatsby", "F. Scott Fitzgerald")
    book4 = Book("Moby Dick", "Herman Melville")

    # Create users
    student = StudentUser("Charlie", "S101")
    teacher = TeacherUser("Mr. Davis", "T201")

    # Composition: Add books and users to the library
    print("\n[Populating Library]")
    my_library.add_book(book1)
    my_library.add_book(book2)
    my_library.add_book(book3)
    my_library.add_book(book4)
    my_library.add_user(student)
    my_library.add_user(teacher)

    # Show initial states
    my_library.show_all_books()

    # Borrowing interactions
    print("\n[Borrowing Books]")
    student.borrow(book1)
    student.borrow(book2)

    # Polymorphism demonstration
    teacher.borrow(book3)
    teacher.borrow(book1)  # Should fail, already borrowed by student

    # List borrowed books
    student.list_books()
    teacher.list_books()

    # Return a book
    print("\n[Returning Books]")
    student.return_book(book1)
    teacher.borrow(book1)  # Should succeed now

    # Final Library State
    my_library.show_all_books()