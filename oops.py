from abc import ABC, abstractmethod

# -------- ABSTRACTION --------
class LibraryItem(ABC):
    def __init__(self, item_id, title):
        self.__item_id = item_id      # encapsulation (private)
        self.__title = title
        self.__issued = False

    # encapsulation → getter methods
    def get_id(self):
        return self.__item_id

    def get_title(self):
        return self.__title

    def is_issued(self):
        return self.__issued

    def issue(self):
        if self.__issued:
            return False
        self.__issued = True
        return True

    def return_item(self):
        if not self.__issued:
            return False
        self.__issued = False
        return True

    @abstractmethod
    def display(self):
        pass


# -------- INHERITANCE --------
class Book(LibraryItem):
    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self.author = author

    # -------- POLYMORPHISM --------
    def display(self):
        status = "Issued" if self.is_issued() else "Available"
        print("Type: Book")
        print("ID:", self.get_id())
        print("Title:", self.get_title())
        print("Author:", self.author)
        print("Status:", status)
        print("------------------------")


class Magazine(LibraryItem):
    def __init__(self, item_id, title, issue_no):
        super().__init__(item_id, title)
        self.issue_no = issue_no

    # -------- POLYMORPHISM --------
    def display(self):
        status = "Issued" if self.is_issued() else "Available"
        print("Type: Magazine")
        print("ID:", self.get_id())
        print("Title:", self.get_title())
        print("Issue No:", self.issue_no)
        print("Status:", status)
        print("------------------------")


# -------- LIBRARY CLASS --------
class Library:
    def __init__(self):
        self.items = []

    def add_book(self):
        item_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        self.items.append(Book(item_id, title, author))
        print("Book added successfully\n")

    def add_magazine(self):
        item_id = input("Enter Magazine ID: ")
        title = input("Enter Title: ")
        issue_no = input("Enter Issue Number: ")
        self.items.append(Magazine(item_id, title, issue_no))
        print("Magazine added successfully\n")

    def view_items(self):
        if not self.items:
            print("Library is empty\n")
            return

        for item in self.items:
            item.display()   # polymorphism

    def issue_item(self):
        item_id = input("Enter Item ID: ")

        for item in self.items:
            if item.get_id() == item_id:
                if item.issue():
                    print("Item issued successfully\n")
                else:
                    print("Item already issued\n")
                return

        print("Item not found\n")

    def return_item(self):
        item_id = input("Enter Item ID: ")

        for item in self.items:
            if item.get_id() == item_id:
                if item.return_item():
                    print("Item returned successfully\n")
                else:
                    print("Item was not issued\n")
                return

        print("Item not found\n")


# -------- MENU PROGRAM --------
library = Library()

while True:
    print("===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Add Magazine")
    print("3. View Items")
    print("4. Issue Item")
    print("5. Return Item")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.add_magazine()
    elif choice == "3":
        library.view_items()
    elif choice == "4":
        library.issue_item()
    elif choice == "5":
        library.return_item()
    elif choice == "6":
        print("Program Closed")
        break
    else:
        print("Invalid choice\n")