from patterns.facade import Library, logger
from colors import green, red, yellow, cyan, bold


def seed(lib):
    lib.add_book("978-8171194501", "Godaan", "Munshi Premchand", "Hindi Literature")
    lib.add_book("978-8171194402", "Gaban", "Munshi Premchand", "Hindi Literature")
    lib.add_book("978-8171198300", "Chandrakanta", "Devaki Nandan Khatri", "Hindi Fantasy")
    lib.register_librarian("L001", "Ashish Kumar", "ashish.kumar@library.com")
    lib.register_member("M001", "Ashutosh Sharma", "ashutosh.sharma@example.com")
    lib.register_member("M002", "Gurveer Singh", "gurveer.singh@example.com")


def prompt(msg):
    return input(msg).strip()


MENU = cyan("""
 1 Add Book        6 Register Member     11 Borrow Book    15 Undo Last Op
 2 Update Book     7 Register Librarian  12 Return Book     0 Exit
 3 Delete Book     8 Update User         13 View Loans
 4 View Books      9 Delete User         14 Check Due Dates
 5 Mark Rare      10 View Users
""")


def main():
    lib = Library()
    seed(lib)

    print(bold("Welcome to the E-Library console app."))
    print("Sample data loaded: books 978-8171194501/978-8171194402/978-8171198300, "
          "librarian L001, members M001/M002.\n")

    while True:
        print(MENU)
        choice = prompt("Choose an option: ")
        try:
            if choice == "0":
                print(bold("Goodbye!"))
                break

            elif choice == "1":
                isbn = prompt("ISBN: ")
                title = prompt("Title: ")
                author = prompt("Author: ")
                category = prompt("Category: ")
                lib.add_book(isbn, title, author, category)
                print(green("Book added."))

            elif choice == "2":
                isbn = prompt("ISBN: ")
                title = prompt("New title (blank = keep): ") or None
                author = prompt("New author (blank = keep): ") or None
                category = prompt("New category (blank = keep): ") or None
                lib.update_book(isbn, title, author, category)
                print(green("Book updated."))

            elif choice == "3":
                isbn = prompt("ISBN: ")
                lib.delete_book(isbn)
                print(green("Book deleted."))

            elif choice == "4":
                books = lib.list_books()
                if not books:
                    print(yellow("No books yet."))
                for book in books:
                    line = lib.describe_book(book)
                    print(" ", green(line) if book.available else yellow(line))

            elif choice == "5":
                isbn = prompt("ISBN to mark as rare: ")
                lib.mark_rare(isbn)
                print(green("Book marked as rare."))

            elif choice == "6":
                uid = prompt("Member ID: ")
                name = prompt("Name: ")
                email = prompt("Email: ")
                lib.register_member(uid, name, email)
                print(green("Member registered."))

            elif choice == "7":
                uid = prompt("Librarian ID: ")
                name = prompt("Name: ")
                email = prompt("Email: ")
                lib.register_librarian(uid, name, email)
                print(green("Librarian registered."))

            elif choice == "8":
                uid = prompt("User ID: ")
                name = prompt("New name (blank = keep): ") or None
                email = prompt("New email (blank = keep): ") or None
                lib.update_user(uid, name, email)
                print(green("User updated."))

            elif choice == "9":
                uid = prompt("User ID: ")
                lib.delete_user(uid)
                print(green("User deleted."))

            elif choice == "10":
                users = lib.list_users()
                if not users:
                    print(yellow("No users yet."))
                for user in users:
                    print(" ", user)

            elif choice == "11":
                isbn = prompt("ISBN: ")
                uid = prompt("Member ID: ")
                days = prompt("Loan days (blank = 14): ")
                days = int(days) if days else 14
                loan = lib.borrow(isbn, uid, days)
                print(green(f"Borrowed. Due {loan.due_date.date()}"))

            elif choice == "12":
                isbn = prompt("ISBN: ")
                uid = prompt("Member ID: ")
                lib.return_book(isbn, uid)
                print(green("Book returned."))

            elif choice == "13":
                loans = lib.list_loans()
                if not loans:
                    print(yellow("No loans yet."))
                for loan in loans:
                    print(" ", green(str(loan)) if loan.returned else cyan(str(loan)))

            elif choice == "14":
                lib.check_due()
                print(green("Due-date check complete."))

            elif choice == "15":
                print(green("Last book operation undone.") if lib.undo() else yellow("Nothing to undo."))

            else:
                print(red("Invalid option."))

        except ValueError as e:
            print(red(f"Error: {e}"))
            logger.warning(str(e))
        except Exception as e:
            print(red(f"Unexpected error: {e}"))
            logger.exception("Unexpected error")


if __name__ == "__main__":
    main()
