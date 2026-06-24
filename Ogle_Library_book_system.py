"""
Author: Rashawn Ogle
Date: June 23, 2026
Program: Library Book Management System
Tier Attempted: Intermediate Level

Description:
This program demonstrates object-oriented programming concepts
including classes, inheritance, method overriding, encapsulation,
and polymorphism through a Library Book Management System.

Output
=== Full Collection ===
978-0316769488    The Catcher in the Rye    by J.D. Salinger          1951   Classic            Available
978-1594631931    The Kite Runner           by Khaled Hosseini        2003   Drama              Available
978-0061120084    To Kill a Mockingbird     by Harper Lee             1960   Fiction            Available
978-0060850524    Brave New World           by Aldous Huxley          1932   Science Fiction    Available
978-0307474278    The Da Vinci Code         by Dan Brown              2003   Mystery            Available
978-0439023481    The Hunger Games          by Suzanne Collins        2008   Young Adult        Available

=== Check Out Operations ===
'The Catcher in the Rye' checked out to Michael.
'The Kite Runner' checked out to Sarah.
'The Catcher in the Rye' is already checked out.

=== Return Operation ===
'The Kite Runner' has been returned and is now available.

=== Collection Sorted by Title ===
978-0060850524    Brave New World           by Aldous Huxley          1932   Science Fiction    Available
978-0316769488    The Catcher in the Rye    by J.D. Salinger          1951   Classic            Checked out to Michael
978-0307474278    The Da Vinci Code         by Dan Brown              2003   Mystery            Available
978-0439023481    The Hunger Games          by Suzanne Collins        2008   Young Adult        Available
978-1594631931    The Kite Runner           by Khaled Hosseini        2003   Drama              Available
978-0061120084    To Kill a Mockingbird     by Harper Lee             1960   Fiction            Available

=== Available Books ===
978-1594631931    The Kite Runner           by Khaled Hosseini        2003   Drama              Available
978-0061120084    To Kill a Mockingbird     by Harper Lee             1960   Fiction            Available
978-0060850524    Brave New World           by Aldous Huxley          1932   Science Fiction    Available
978-0307474278    The Da Vinci Code         by Dan Brown              2003   Mystery            Available
978-0439023481    The Hunger Games          by Suzanne Collins        2008   Young Adult        Available

--- Polymorphism Demonstration ---

978-1612680194    Rich Dad Poor Dad         by Robert Kiyosaki        1997   Finance            Available
check_out result: True
status: Checked out to Test Patron

978-0812981605    The Power of Habit        by Charles Duhigg         2012   Self Help          Available
check_out result: True
status: Checked out to Test Patron

978-1449355739    Learning Python           by Mark Lutz              2013   Programming        Digital — available for download
   [Format: PDF | 6.2 MB]
check_out result: True
status: Digital — 1 active download(s)

978-1593275990    Automate the Boring Stuff by Al Sweigart            2015   Programming        Digital — available for download
   [Format: EPUB | 3.1 MB]
check_out result: True
status: Digital — 1 active download(s)

978-0735211292    Atomic Habits             by James Clear            2018   Self Help          Available
   [Narrator: James Clear | Duration: 11.5 hrs]
check_out result: True
status: Checked out to Test Patron

978-1585424337    Think and Grow Rich       by Napoleon Hill          1937   Finance            Available
   [Narrator: Dennis Logan | Duration: 9.0 hrs]
check_out result: True
status: Checked out to Test Patron

978-0199573158    Oxford Dictionary         by Oxford Press           2010   Reference          In-Library Use Only (Edition 12)
   [Reference — Edition 12 — In-Library Use Only]
Reference books are for in-library use only and cannot be checked out.
check_out result: False
status: In-Library Use Only (Edition 12)

978-0849304859    CRC Handbook              by CRC Press              2014   Reference          In-Library Use Only (Edition 97)
   [Reference — Edition 97 — In-Library Use Only]
Reference books are for in-library use only and cannot be checked out.
check_out result: False
status: In-Library Use Only (Edition 97)



"""



class Book:
    """Represents a regular library book."""

    def __init__(self, title, author, isbn, year, genre):
        """Initializes a Book object."""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    def __str__(self):
        """Returns a formatted string for the book."""
        return (
            f"{self.isbn:<17} {self.title:<25} by {self.author:<22} "
            f"{self.year:<6} {self.genre:<18} {self.get_status()}"
        )

    def check_out(self, patron_name):
        """Checks out the book if it is available."""
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    def return_book(self):
        """Returns the book and makes it available again."""
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."

    def get_status(self):
        """Returns the current status of the book."""
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"


class EBook(Book):
    """Represents a digital book."""

    def __init__(self, title, author, isbn, year, genre, file_format, file_size_mb):
        """Initializes an EBook object."""
        super().__init__(title, author, isbn, year, genre)
        self.file_format = file_format
        self.file_size_mb = file_size_mb
        self.active_downloads = 0

    def check_out(self, patron_name):
        """Allows an eBook to be downloaded multiple times."""
        self.active_downloads += 1
        return True

    def get_status(self):
        """Returns the digital download status."""
        if self.active_downloads == 0:
            return "Digital — available for download"
        return f"Digital — {self.active_downloads} active download(s)"

    def __str__(self):
        """Returns formatted eBook details."""
        return (
            super().__str__()
            + f"\n   [Format: {self.file_format} | {self.file_size_mb} MB]"
        )

    def get_download_info(self):
        """Returns download information for the eBook."""
        return (
            f"Format: {self.file_format} | Size: {self.file_size_mb} MB | "
            f"Downloads: {self.active_downloads}"
        )


class AudioBook(Book):
    """Represents an audiobook."""

    def __init__(self, title, author, isbn, year, genre, narrator, duration_hours):
        """Initializes an AudioBook object."""
        super().__init__(title, author, isbn, year, genre)
        self.narrator = narrator
        self.duration_hours = duration_hours

    def __str__(self):
        """Returns formatted audiobook details."""
        return (
            super().__str__()
            + f"\n   [Narrator: {self.narrator} | Duration: {self.duration_hours} hrs]"
        )

    def get_listening_info(self):
        """Returns listening information for the audiobook."""
        info = (
            f"Narrated by {self.narrator}. "
            f"Listening time: {self.duration_hours} hours."
        )

        if self.duration_hours > 10:
            info += " (Long listen — plan accordingly!)"

        return info


class ReferenceBook(Book):
    """Represents a reference book that cannot be checked out."""

    def __init__(self, title, author, isbn, year, genre, edition):
        """Initializes a ReferenceBook object."""
        super().__init__(title, author, isbn, year, genre)
        self.edition = edition
        self.available = False

    def check_out(self, patron_name):
        """Prevents reference books from being checked out."""
        print("Reference books are for in-library use only and cannot be checked out.")
        return False

    def return_book(self):
        """Returns a message because reference books do not need to be returned."""
        return "Reference books do not need to be returned."

    def get_status(self):
        """Returns the reference book status."""
        return f"In-Library Use Only (Edition {self.edition})"

    def __str__(self):
        """Returns formatted reference book details."""
        return (
            super().__str__()
            + f"\n   [Reference — Edition {self.edition} — In-Library Use Only]"
        )


# ---------------- Main Program ----------------

collection = [
    Book("The Catcher in the Rye", "J.D. Salinger", "978-0316769488", 1951, "Classic"),
    Book("The Kite Runner", "Khaled Hosseini", "978-1594631931", 2003, "Drama"),
    Book("To Kill a Mockingbird", "Harper Lee", "978-0061120084", 1960, "Fiction"),
    Book("Brave New World", "Aldous Huxley", "978-0060850524", 1932, "Science Fiction"),
    Book("The Da Vinci Code", "Dan Brown", "978-0307474278", 2003, "Mystery"),
    Book("The Hunger Games", "Suzanne Collins", "978-0439023481", 2008, "Young Adult")
]

print("=== Full Collection ===")
for book in collection:
    print(book)

print("\n=== Check Out Operations ===")

if collection[0].check_out("Michael"):
    print(f"'{collection[0].title}' checked out to Michael.")
else:
    print(f"'{collection[0].title}' is already checked out.")

if collection[1].check_out("Sarah"):
    print(f"'{collection[1].title}' checked out to Sarah.")
else:
    print(f"'{collection[1].title}' is already checked out.")

if collection[0].check_out("David"):
    print(f"'{collection[0].title}' checked out to David.")
else:
    print(f"'{collection[0].title}' is already checked out.")

print("\n=== Return Operation ===")
print(collection[1].return_book())

print("\n=== Collection Sorted by Title ===")
sorted_collection = sorted(collection, key=lambda b: b.title)

for book in sorted_collection:
    print(book)

print("\n=== Available Books ===")
available_books = [book for book in collection if book.available]

for book in available_books:
    print(book)


print("\n--- Polymorphism Demonstration ---")

mixed_collection = [
    Book("Rich Dad Poor Dad", "Robert Kiyosaki", "978-1612680194", 1997, "Finance"),
    Book("The Power of Habit", "Charles Duhigg", "978-0812981605", 2012, "Self Help"),

    EBook("Learning Python", "Mark Lutz", "978-1449355739", 2013, "Programming", "PDF", 6.2),
    EBook("Automate the Boring Stuff", "Al Sweigart", "978-1593275990", 2015, "Programming", "EPUB", 3.1),

    AudioBook("Atomic Habits", "James Clear", "978-0735211292", 2018, "Self Help", "James Clear", 11.5),
    AudioBook("Think and Grow Rich", "Napoleon Hill", "978-1585424337", 1937, "Finance", "Dennis Logan", 9.0),

    ReferenceBook("Oxford Dictionary", "Oxford Press", "978-0199573158", 2010, "Reference", 12),
    ReferenceBook("CRC Handbook", "CRC Press", "978-0849304859", 2014, "Reference", 97)
]

for item in mixed_collection:
    print("\n" + str(item))
    result = item.check_out("Test Patron")
    print("check_out result:", result)
    print("status:", item.get_status())
