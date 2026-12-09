from mylibrary.library import Library

if __name__ == "__main__":
    lib = Library()
    while True:
        print("""
        1.add book
        2.remove book
        3.search book
        4.show books
        5.exit""")
        choice = input("enter your choice: ")
        if not choice == "1" or "2"or "3" or "4" or "5":
            print("please enter a valid number")
            continue
        if choice == "1":
            book_title = input("enter title: ")
            book_author = input("enter author: ")
            lib.add_book(book_title,book_author)
        elif choice == "2":
            remove_title = input("enter title: ")
            lib.remove_book(remove_title)
        elif choice == "3":
            search_title = input("enter title: ")
            lib.search_book(search_title)
        elif choice == "4":
            lib.show_books()
        elif choice == "5":
            break


