class Book:
    def __init__ (self,book_id,title,author,total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies
    def __str__ (self):
        return (f"ID: {self.book_id} - {self.title} by {self.author} (Available: {self.available_copies}/{self.total_copies})")
    def to_csv_string(self):
        return (f"{self.book_id},{self.title},{self.author},{self.total_copies}")

class Member:
    def __init__ (self,member_id,name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
    def __str__ (self):
        return (f"Member: {self.name}(ID:{self.member_id}) - Books:{self.borrowed_books}")
    def to_csv_string(self):
        borrowed_books_ids = ""
        for i in range (len(self.borrowed_books)):
            borrowed_books_ids = borrowed_books_ids + ";" + self.borrowed_books[i]
        borrowed_books_ids = borrowed_books_ids[1:]
        return (f"{self.name},{self.member_id},{borrowed_books_ids}")

class Library:
    def __init__ (self):
        self.books = []
        self.members = []
        
    def find_bookid(self,book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None
        
    def find_memberid(self,member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None
        
    def add_book(self,book_id,title,author,total_copies):
        if self.find_bookid(book_id):
            print("Error: Book with this ID already exists.")
            return
        new_book = Book(book_id,title,author,total_copies)
        self.books.append(new_book)
        print(f"{new_book} has successfully been added.")
        
    def register_member(self,member_id,name):
        if self.find_memberid(member_id):
            print("Error: Member with this ID already exists.")
            return
        new_member = Member(member_id,name)
        self.members.append(new_member)
        print(f"{new_member} has successfully been registered.")
        
    def checkout_book(self,member_id,book_id):
        member = self.find_memberid(member_id)
        book = self.find_bookid(book_id)
        if book.available_copies == 0:
            print("Error: No available copies of this book.")
        elif book.available_copies > 0:
            book.available_copies -= 1
            member.borrowed_books.append(book.book_id)
            print(f"Success: '{book.title}' checked out to {member.name}.")
        if not member:
            print("Error: Member Not Found.")
        if not book:
            print("Error: Book Not Found.")

    def display_books(self):
        for i in self.books:
            print(i)
            
    def display_members(self):
        borrowed_books_title = []
        for i in self.members:
            for j in i.borrowed_books:
                for a in self.books:
                    if j == a.book_id:
                        borrowed_books_title.append(a.title)
            print(f"Member: {i.name} (ID:{i.member_id}) - Books:{borrowed_books_title}")

    def save_data(self,book_file,member_file):
        try:
            member_filename = open(member_file,"w")
            for i in self.members:
                member_filename.write(i.to_csv_string())
                member_filename.write("\n")
            print("Data saved successfully")
            member_filename.close()
        except IOError:
            print("Error: Could not save data into files")
        try:
            book_filename = open(book_file,"w")
            for i in self.books:
                book_filename.write(i.to_csv_string())
                book_filename.write("\n")
            print("Data saved successfully")
            book_filename.close()
        except IOError:
            print("Error: Could not save data into files")

    def load_data(self,book_file,member_file):
        self.members = []
        self.books = []
        try:
            book_filename = open(book_file,"r")
            for line in book_filename:
                parts = line.strip().split(",")
                try:
                    book_id,title,author,total_copies_str = parts
                    total_copies = int(total_copies_str)
                    self.books.append(Book(book_id,title,author,total_copies))
                except ValueError:
                    print("Warning: Skipping Book Line")
            member_filename = open(member_file,"r")
            for line in member_filename:
                parts = line.strip().split(",")
                try:
                    member_id,name,borrowed_books_ids = parts
                    member = Member(member_id,name)
                    if borrowed_books_ids:
                        bookids = borrowed_books_ids.split(";")
                        for book_id in bookids:
                            member.borrowed_books.append(int(book_id))
                    self.members.append(member)
                except ValueError:
                    print("Warning: Skipping Member Line")
            print("Data loaded successfully!")
            member_filename.close()
            book_filename.close()
        except FileNotFoundError:
            print("Error: File was not found")
            self.members = []
            self.books = []
        except Exception as e:
            print("An unexpected error occured while loading files")
            self.members = []
            self.books = []

def main():
    system = Library()
    member_file = "members.csv"
    book_file = "books.csv"
    print("Library Resource Management System")
    print("Attempting to load data from 'members.csv' and 'books.csv'...")
    system.load_data(book_file,member_file)

    while True:
        print(" ")
        print("-"*25)
        print("1. Add New Book")
        print("2. Register New Member")
        print("3. Checkout a Book")
        print("4. Display All Books")
        print("5. Display All Members")
        print("6. Save Data")
        print("7. Load Data")
        print("8. Exit")
        print("-"*25)

        choice = input("> ")

        if choice == "1":
            try:
                book_id = input("Enter Book ID: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                total_copies = int(input("Enter Total Copies: "))
                system.add_book(book_id,title,author,total_copies)
            except ValueError:
                print("Invalid input. Please enter a whole number for total copies.")

        elif choice == "2":
            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")
            system.register_member(member_id,name)

        elif choice == "3":
            member_id = input("Enter Member ID to checkout: ")
            book_id = input("Enter Book ID to borrow: ")
            system.checkout_book(member_id,book_id)

        elif choice == "4":
            print("Current Books in Library:")
            system.display_books()

        elif choice == "5":
            print("Current Members:")
            system.display_members()

        elif choice == "6":
            system.save_data(book_file,member_file)

        elif choice == "7":
            book_file = input("Enter Book File: ")
            member_file = input("Enter Member file: ")
            system.load_data(book_file,member_file)

        elif choice == "8":
            print("Exiting program. Goodbye!")
            False
            break

        else:
            print("Invalid choice.Please choose a number from 1-8.")

if __name__ == "__main__":
    main()    
            
        
                    
                    
        
            
        
        
    
                
