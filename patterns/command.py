from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class AddBookCommand(Command):
    def __init__(self, catalog, book):
        self.catalog = catalog
        self.book = book

    def execute(self):
        self.catalog.add(self.book)

    def undo(self):
        self.catalog.remove(self.book.isbn)


class UpdateBookCommand(Command):
    def __init__(self, catalog, isbn, **fields):
        self.catalog = catalog
        self.isbn = isbn
        self.fields = fields
        self.old = {}

    def execute(self):
        book = self.catalog.get(self.isbn)
        for key, value in self.fields.items():
            if value:
                self.old[key] = getattr(book, key)
                setattr(book, key, value)

    def undo(self):
        book = self.catalog.get(self.isbn)
        for key, value in self.old.items():
            setattr(book, key, value)


class DeleteBookCommand(Command):
    def __init__(self, catalog, isbn):
        self.catalog = catalog
        self.isbn = isbn
        self.book = None

    def execute(self):
        self.book = self.catalog.get(self.isbn)
        self.catalog.remove(self.isbn)

    def undo(self):
        if self.book:
            self.catalog.add(self.book)


class CommandInvoker:
    def __init__(self):
        self.history = []

    def run(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if not self.history:
            return False
        self.history.pop().undo()
        return True
