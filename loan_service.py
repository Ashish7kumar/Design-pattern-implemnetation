from datetime import datetime

from models import Loan
from patterns import Subject


class LoanService(Subject):
    """Attaches a Member (Observer) when they borrow, and notifies them
    (via Member.update -> NotifierAdapter) about due dates."""

    def __init__(self, catalog):
        super().__init__()
        self.catalog = catalog
        self.loans = {}  # isbn -> Loan

    def borrow(self, isbn, member, days=14):
        book = self.catalog.get(isbn)
        if not book:
            raise ValueError(f"Book '{isbn}' not found.")
        if not book.available:
            raise ValueError(f"'{book.title}' is already borrowed.")
        book.available = False
        loan = Loan(isbn, member, days)
        self.loans[isbn] = loan
        member.borrowed.append(isbn)
        self.attach(member)
        return loan

    def return_book(self, isbn, member):
        loan = self.loans.get(isbn)
        if not loan or loan.returned:
            raise ValueError(f"No active loan for '{isbn}'.")
        loan.returned = True
        book = self.catalog.get(isbn)
        if book:
            book.available = True
        if isbn in member.borrowed:
            member.borrowed.remove(isbn)
        if not any(l.member is member and not l.returned for l in self.loans.values()):
            self.detach(member)
        return loan

    def check_due(self):
        for loan in self.loans.values():
            if loan.returned:
                continue
            days_left = (loan.due_date - datetime.now()).days
            if loan.is_overdue():
                loan.member.update(f"OVERDUE: '{loan.isbn}' was due {loan.due_date.date()}.")
            elif days_left <= 2:
                loan.member.update(f"REMINDER: '{loan.isbn}' due {loan.due_date.date()} ({days_left}d left).")
