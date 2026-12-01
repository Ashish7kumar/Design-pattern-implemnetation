class RareBook:
    """Wraps a Book to add a 'rare' label without changing the Book class."""

    def __init__(self, book):
        self.book = book

    def __str__(self):
        return f"{self.book} [RARE]"
