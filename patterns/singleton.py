class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Catalog(metaclass=SingletonMeta):
    def __init__(self):
        self.books = {}

    def add(self, book):
        if book.isbn in self.books:
            raise ValueError(f"Book '{book.isbn}' already exists.")
        self.books[book.isbn] = book

    def remove(self, isbn):
        if isbn not in self.books:
            raise ValueError(f"Book '{isbn}' not found.")
        del self.books[isbn]

    def get(self, isbn):
        return self.books.get(isbn)

    def all(self):
        return list(self.books.values())


class Registry(metaclass=SingletonMeta):
    def __init__(self):
        self.users = {}

    def add(self, user):
        if user.uid in self.users:
            raise ValueError(f"User '{user.uid}' already exists.")
        self.users[user.uid] = user

    def remove(self, uid):
        if uid not in self.users:
            raise ValueError(f"User '{uid}' not found.")
        del self.users[uid]

    def get(self, uid):
        return self.users.get(uid)

    def all(self):
        return list(self.users.values())
