import ui
from core import Library

def program_loop(library : Library):
    choice = ui.menu_options()
    if choice == 1:
        ui.add_book(library)
    elif choice == 2:
        ui.print_library_books(library)
    elif choice == 3:
        ui.print_books_by_prefix(library)
    elif choice == 4:
        ui.add_user(library)
    elif choice == 5:
        ui.borrow_book(library)
    elif choice == 6:
        ui.return_book(library)
    elif choice == 7:
        ui.print_users_borrowed_book(library)
    elif choice == 8:
        ui.print_users(library)

if __name__ == '__main__':
    library = Library()
    while True:
        program_loop(library)