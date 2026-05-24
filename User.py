class User:

    def __init__(self, name : str, user_id : str):
        self.name = name
        self.id = user_id
        self.books_borrowed = set()

    def borrow_book(self, book_id : str) -> bool:
        if book_id in self.books_borrowed:
            return False
        self.books_borrowed.add(book_id)
        return True

    def return_book(self, book_id : str) -> bool:
        if book_id not in self.books_borrowed:
            return False
        self.books_borrowed.remove(book_id)
        return True

    def get_books_borrowed(self) -> list[str]:
        return list(self.books_borrowed)