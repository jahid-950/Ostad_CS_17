# 4) Store product names, quantities, and prices. Calculate available stock value.
product = {}

while True:
    print(product)
    name = input("Enter product name or type 'exit' to quit: ").strip()
    if name == "exit":
        break

    quantities = int(input("Enter product quantities: "))
    price = float(input("Enter product price: "))

    product.setdefault(name, {})
    product[name]["quantities"] = quantities
    product[name]["price"] = price