class Book:
    def __init__(self,title, author, book_id, book_publisher):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.book_publisher = book_publisher

    def __str__(self):
        return f"{self.title}, {self.author}, {self.book_id}, {self.book_publisher}"

book1 = Book("Learn to invest","Peter Lynch", "B001", "Penguin House")
book2 = Book(input("Please enter a title of the book: "), input("Please enter name of the author: "), input("Please enter book ID: "), input("Who is the book publisher?"))
print(book1)