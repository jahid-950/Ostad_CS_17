# 1) Develop a simple library management system.

books = {}

def add():
    title = input("Title: ").strip()
    quantities = int(input("Quantities: "))
    price_val = float(input("Price: "))

    entry = books.setdefault(title, {"quantities": 0, "price": 0.0})
    entry["quantities"] += quantities
    entry["price"] = price_val


def borrow():
    title = input("Title: ").strip()
    if title not in books:
        print("Book not found.")
        return
    if books[title]["quantities"] <= 0:
        print("No copies available.")
        return
    books[title]["quantities"] -= 1


def update_price():
    title = input("Title: ").strip()
    if title not in books:
        print("Book not found.")
        return
    books[title]["price"] = float(input("Price: "))


def back():
    title = input("Title: ").strip()
    if title not in books:
        print("Book not found.")
        return
    books[title]["quantities"] += 1


def show_books():
    print("\nCurrent Library:", books, "\n")


while True:
    print("Add a book to library insert: 'add'")
    print("Update a book price insert: 'price'")
    print("Borrow a book from library insert: 'borrow'")
    print("Return a book to library insert: 'back'")
    print("Exit insert: 'exit'")

    user_input = input("Choose your option: ").strip().lower()

    if user_input == "add":
        add()
    elif user_input == "price":
        update_price()
    elif user_input == "borrow":
        borrow()
    elif user_input == "back":
        back()
    elif user_input == "exit":
        break
    else:
        print("Invalid option.")
        continue

    show_books()