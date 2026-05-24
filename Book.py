class Book:

    def __init__(self, name : str, book_id : str, quantity : int):
        self.name = name
        self.id = book_id
        self.quantity = quantity
        self.users_borrowing = set()

    def borrow_book(self, user_id : str) -> bool:
        if self.quantity == 0 or user_id in self.users_borrowing:
            return False
        self.users_borrowing.add(user_id)
        self.quantity -= 1
        return True

    def return_book(self, user_id : str) -> bool:
        if user_id not in self.users_borrowing:
            return False
        self.users_borrowing.remove(user_id)
        self.quantity += 1
        return True

    def get_users_borrowed(self) -> list[str]:
        return list(self.users_borrowing)

    def can_be_borrowed(self) -> bool:
        return self.quantity > 0