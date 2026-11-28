class Book:  # User defined type
    """Represents a book in a library."""

# Creating an instance of the Book class
my_book = Book()  # Calling the constructor
print(type(my_book))  # Output: <class '__main__.Book'>

class Book:
    """Represents a book in a library."""

my_book = Book()
my_book.title = "1984"
my_book.author = "George Orwell"
my_book.year = 1949

# Accessing attributes
print(f"{my_book.title} by {my_book.author}, published in {my_book.year}.")

def display_book(book):
    print(f"{book.title} by {book.author}, published in {book.year}.")

my_book = Book()
my_book.title = "The Great Gatsby"
my_book.author = "F. Scott Fitzgerald"
my_book.year = 1925

display_book(my_book)
