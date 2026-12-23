# 4) Store product names, quantities, and prices. Calculate available stock value.
products = {}

while True:
    stock_value = sum(
        info["quantities"] * info["price"]
        for info in products.values()
    )
    print(products)
    print(f"Stock Value: {stock_value:.2f}")

    name = input("Enter product name or type 'exit' to quit: ").strip()
    if name == "exit":
        break

    quantities = int(input("Enter product quantities: "))
    price = float(input("Enter product price: "))

    entry = products.setdefault(name, {"quantities": 0, "price": 0.0})
    entry["quantities"] += quantities
    entry["price"] = price