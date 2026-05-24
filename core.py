from Book import Book
from User import User

class Library:

    def __init__(self):
        self.users = dict()
        self.books = dict()
        self.prefixes = dict()

    def add_book(self, book_name : str, book_id : str, quantity : int) -> str:
        if book_id in self.books:
            return f'ID : {book_id} exists already'
        new_book = Book(book_name, book_id, quantity)
        self.books[book_id] = new_book
        self.__add_all_prefixes(book_name, book_id)
        return f'Book {book_name} added successfully with id : {book_id}'

    def get_books_by_prefix(self, prefix : str) -> list[str]:
        if prefix not in self.prefixes:
            return []
        return [self.books[book_id].name for book_id in self.prefixes[prefix]]

    def add_user(self, user_name : str, user_id : str) -> str:
        if user_id in self.users:
            return f'ID : {user_id} exists already'
        new_user = User(user_name, user_id)
        self.users[user_id] = new_user
        return f'User {user_name} added successfully with id : {user_id}'

    def borrow_book(self, user_id : str, book_id : str) -> str:
        if user_id not in self.users or book_id not in self.books:
            return 'Invalid user_id or invalid book_id'
        user = self.users[user_id]
        book = self.books[book_id]
        if not book.can_be_borrowed():
            return f'All {book.name} books are out of stock'
        if user.id in book.users_borrowing:
            return f'User {user.name} has already borrowed book {book.name}'
        book.borrow_book(user_id)
        user.borrow_book(book_id)
        return f'User {user.name} has borrowed book {book.name} successfully'

    def return_book(self, user_id : str, book_id : str) -> str:
        if user_id not in self.users or book_id not in self.books:
            return 'Invalid user_id or invalid book_id'
        user = self.users[user_id]
        book = self.books[book_id]
        if user.id not in book.users_borrowing:
            return f"User {user.name} didn't borrow book {book.name} before"
        book.return_book(user_id)
        user.return_book(book_id)
        return f'User {user.name} has returned book {book.name} successfully'

    def get_users_borrowed_book(self, book_id) -> list[str]:
        if book_id not in self.books:
            return ['Invalid book id']
        book = self.books[book_id]
        return [self.users[user_id].name for user_id in book.users_borrowing]

    def get_all_users(self) -> str:
        msg = ''
        for user in self.users.values():
            msg += f'\nName : {user.name}\t\t, ID : {user.id}'
            for book_id in user.books_borrowed:
                book = self.books[book_id]
                msg += f'\n\t\tBorrowed Book {book.name} with ID {book.id}'
        if not msg:
            msg = 'No users are there yet'
        return msg

    def get_all_books(self) -> str:
        msg = ''
        for book in self.books.values():
            msg += f'\nBook : {book.name}\t\t, ID : {book.id}\t\t, remaining : {book.quantity}'
            for user_id in book.users_borrowing:
                user = self.users[user_id]
                msg += f'\n\t\tBorrowed by {user.name} with ID {user.id}'
        if not msg:
            msg = 'No books are there yet'
        return msg

    def __add_all_prefixes(self, book_name : str, book_id : str):
        for i in range(1, len(book_name) + 1):
            prefix = book_name[:i]
            self.prefixes.setdefault(prefix, [])
            self.prefixes[prefix].append(book_id)
