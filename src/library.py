class Library:
    def __init__(self):
        # Dictionary to store books
        # Key: book_id, Value: book details
        self.books = {}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Duplicate Book ID")

        self.books[book_id] = {
            "title": title,
            "author": author,
            "borrowed": False
        }
