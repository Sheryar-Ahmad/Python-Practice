class Inventory:
    def __init__(self):
        self.stock = {}

    def add_product(self, name, price, quantity):
        if name in self.stock:
            self.stock[name]["quantity"] += quantity
        else:
            self.stock[name] = {"price": price, "quantity": quantity}

    def sell_product(self, name, quantity):
        if name not in self.stock:
            print(f"Error: {name} not found.")
            return
        if self.stock[name]["quantity"] < quantity:
            print(f"Error: Not enough {name} in stock.")
            return
        self.stock[name]["quantity"] -= quantity
        print(f"Sold {quantity} {name}(s).")

    def low_stock_alert(self, threshold=5):
        alerts = []
        for name, info in self.stock.items():
            if info["quantity"] <= threshold:
                alerts.append(name)
        return alerts

    def total_value(self):
        total = 0
        for info in self.stock.values():
            total += info["price"] * info["quantity"]
        return total

    def show_inventory(self):
        print("\n--- INVENTORY ---")
        for name, info in self.stock.items():
            print(f"{name:<12} | Qty: {info['quantity']:<3} | Price: ${info['price']:.2f}")
        print(f"Total Value: ${self.total_value():.2f}")
        print("-----------------\n")


if __name__ == "__main__":
    store = Inventory()

    store.add_product("Keyboard", 45.00, 10)
    store.add_product("Mouse", 20.00, 8)
    store.add_product("Monitor", 150.00, 3)
    store.add_product("Mouse", 20.00, 2)

    store.show_inventory()

    store.sell_product("Mouse", 5)
    store.sell_product("Monitor", 4)

    print("Low stock items:", store.low_stock_alert(5))

    store.show_inventory()
