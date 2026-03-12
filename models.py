# ByteBites Core Models
# Classes: Customer, MenuItem, Menu, Order


class MenuItem:
    """A single food item with name, price, category, and popularity rating."""

    def __init__(self, name: str, price: float, category: str, popularity: int):
        self.name = name
        self.price = price
        self.category = category
        self.popularity = popularity

    def __repr__(self):
        return f"MenuItem('{self.name}', ${self.price:.2f}, {self.category}, pop={self.popularity})"


class Menu:
    """A collection of MenuItems that supports filtering and sorting."""

    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem):
        self.items.append(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [item for item in self.items if item.category == category]

    def sort_by_price(self) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.price)

    def sort_by_popularity(self) -> list[MenuItem]:
        return sorted(self.items, key=lambda item: item.popularity, reverse=True)


class Order:
    """A transaction grouping selected MenuItems and computing total cost."""

    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem):
        self.items.append(item)

    def calculate_total(self) -> float:
        return sum(item.price for item in self.items)

    def __repr__(self):
        return f"Order({len(self.items)} items, total=${self.calculate_total():.2f})"


class Customer:
    """A user with a name and purchase history."""

    def __init__(self, name: str):
        self.name = name
        self.purchase_history: list[Order] = []

    def is_verified(self) -> bool:
        return len(self.purchase_history) > 0

    def add_to_history(self, order: Order):
        self.purchase_history.append(order)

    def __repr__(self):
        return f"Customer('{self.name}', orders={len(self.purchase_history)})"
