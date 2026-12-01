from abc import ABC, abstractmethod
from models import Member, Librarian


class UserFactory(ABC):
    @abstractmethod
    def create(self, uid, name, email):
        pass


class MemberFactory(UserFactory):
    def __init__(self, notifier):
        self.notifier = notifier

    def create(self, uid, name, email):
        return Member(uid, name, email, self.notifier)


class LibrarianFactory(UserFactory):
    def create(self, uid, name, email):
        return Librarian(uid, name, email)
