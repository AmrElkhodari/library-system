
from core import Library

def __read_number(msg : str, start = -float('inf'), end = float('inf')) -> int:
    number = 0
    while True:
        print(msg, end = ' ')
        number = input()
        if not number.isdecimal():
            print('Invalid Input! Try Again.')
        elif not start <= int(number) <= end:
            print('Invalid Range! Try Again.')
        else:
            break
    return int(number)

def menu_options() -> int:
    print('\nProgram Options:')
    print('1) Add Book')
    print('2) Print Library Books')
    print('3) Print Books by Prefix')
    print('4) Add User')
    print('5) Borrow Book')
    print('6) Return Book')
    print('7) Print Users Borrowed Book')
    print('8) print Users')
    return __read_number('Enter your choice : ', 1, 8)

def add_book(library : Library):
    book_name = input('Enter book name : ')
    book_id = input('Enter book id : ')
    quantity = __read_number('Enter available quantity of the book : ')
    result = library.add_book(book_name, book_id, quantity)
    print(result)

def add_user(library : Library):
    user_name = input('Enter user name : ')
    user_id = input('Enter user id : ')
    result = library.add_user(user_name, user_id)
    print(result)

def print_library_books(library : Library):
    print(library.get_all_books())

def print_books_by_prefix(library : Library):
    prefix = input('Enter prefix of book name : ')
    books = library.get_books_by_prefix(prefix)
    for idx, book in enumerate(books):
        print(f'{idx + 1}) {book}')

def borrow_book(library : Library):
    user_id = input('Enter id of user : ')
    book_id = input('Enter id of book : ')
    result = library.borrow_book(user_id, book_id)
    print(result)

def return_book(library : Library):
    user_id = input('Enter id of the user : ')
    book_id = input('Enter id of the book : ')
    result = library.return_book(user_id, book_id)
    print(result)

def print_users_borrowed_book(library : Library):
    book_id = input('Enter id of the book : ')
    users = library.get_users_borrowed_book(book_id)
    for idx, user in enumerate(users):
        print(f'{idx + 1}) {user}')

def print_users(library : Library):
    print(library.get_all_users())
