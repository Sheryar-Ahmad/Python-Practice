class Library:
    def __init__(self):
        self.titles = []
        self.authors = []
        self.available = []

    def add_book(self, title, author):
        self.titles.append(title)
        self.authors.append(author)
        self.available.append(True)

    def borrow_book(self, title):
        for i in range(len(self.titles)):
            if self.titles[i] == title:
                if self.available[i] == True:
                    self.available[i] = False
                    print("Borrowed:", title)
                else:
                    print("Sorry, already borrowed:", title)
                return
        print("Book not found:", title)

    def return_book(self, title):
        for i in range(len(self.titles)):
            if self.titles[i] == title:
                if self.available[i] == False:
                    self.available[i] = True
                    print("Returned:", title)
                else:
                    print("Already in library:", title)
                return
        print("Book not found:", title)

    def find_by_author(self, author):
        found = []
        for i in range(len(self.titles)):
            if self.authors[i] == author:
                found.append(self.titles[i])
        return found

    def show_books(self):
        print("\n--- LIBRARY ---")
        for i in range(len(self.titles)):
            if self.available[i] == True:
                status = "Available"
            else:
                status = "Borrowed"
            print(self.titles[i], "|", self.authors[i], "|", status)
        print("---------------\n")


if __name__ == "__main__":
    lib = Library()

    lib.add_book("Clean Code", "Robert Martin")
    lib.add_book("The Pragmatic Programmer", "Andrew Hunt")
    lib.add_book("Python Crash Course", "Eric Matthes")

    lib.show_books()

    lib.borrow_book("Clean Code")
    lib.borrow_book("Clean Code")
    lib.return_book("Clean Code")

    print("Books by Eric Matthes:", lib.find_by_author("Eric Matthes"))

    lib.show_books()
