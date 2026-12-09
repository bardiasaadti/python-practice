class Library:
    def __init__(self):
        self.books = []
    def add_book(self, title, author):
        book = {"title": title,"author" : author}
        self.books.append(book)
        print("added succesfully")
    def remove_book(self,title):
        for book in self.books:
            if book["title"] == title:
                self.books.remove(book)
                print("done!")
                return

        print("the book that you want to remove doesn't exist!")
    def search_book(self, title):
        for book in self.books:
            if book["title"] == title:
                print(f"founded\n"
                      f"{title} : {book["author"]}")
                return
        print("the book that you want to search doesn't exist!")
    def show_books(self):
        for book in self.books:
            print(book["title"] , ":", book["author"])



