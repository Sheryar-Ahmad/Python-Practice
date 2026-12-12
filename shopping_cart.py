class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        self.items.append({
            "name": name,
            "price": price,
            "quantity": quantity
        })

    def remove_item(self, name):
        for item in self.items:
            if item["name"] == name:
                self.items.remove(item)
                return True
        return False

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return total

    def show_cart(self):
        if not self.items:
            print("Your cart is empty.")
            return

        print("\n--- YOUR CART ---")
        for item in self.items:
            cost = item["price"] * item["quantity"]
            print(f"{item['quantity']}x {item['name']:<10} | ${cost:.2f}")
        print(f"Total: ${self.calculate_total():.2f}")
        print("-----------------\n")


if __name__ == "__main__":
    my_cart = ShoppingCart()

    my_cart.add_item("Apple", 0.50, 4)
    my_cart.add_item("Bread", 2.50, 1)
    my_cart.add_item("Milk", 3.20, 2)

    my_cart.show_cart()

    print("Removing Bread...")
    my_cart.remove_item("Bread")

    my_cart.show_cart()
