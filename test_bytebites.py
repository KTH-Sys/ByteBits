import pytest
from models import Customer, MenuItem, Menu, Order


# --- MenuItem Tests ---

class TestMenuItem:
    def test_create_menu_item(self):
        item = MenuItem("Spicy Burger", 8.99, "Entrees", 5)
        assert item.name == "Spicy Burger"
        assert item.price == 8.99
        assert item.category == "Entrees"
        assert item.popularity == 5


# --- Menu Tests ---

class TestMenu:
    def setup_method(self):
        self.menu = Menu()
        self.burger = MenuItem("Spicy Burger", 8.99, "Entrees", 5)
        self.soda = MenuItem("Large Soda", 2.49, "Drinks", 3)
        self.cake = MenuItem("Chocolate Cake", 5.99, "Desserts", 4)
        self.water = MenuItem("Water", 1.00, "Drinks", 2)
        for item in [self.burger, self.soda, self.cake, self.water]:
            self.menu.add_item(item)

    def test_filter_by_category_returns_matching_items(self):
        drinks = self.menu.filter_by_category("Drinks")
        assert len(drinks) == 2
        assert all(item.category == "Drinks" for item in drinks)

    def test_filter_by_category_no_matches(self):
        result = self.menu.filter_by_category("Breakfast")
        assert result == []

    def test_sort_by_price_ascending(self):
        sorted_items = self.menu.sort_by_price()
        prices = [item.price for item in sorted_items]
        assert prices == sorted(prices)

    def test_sort_by_popularity_descending(self):
        sorted_items = self.menu.sort_by_popularity()
        pops = [item.popularity for item in sorted_items]
        assert pops == sorted(pops, reverse=True)


# --- Order Tests ---

class TestOrder:
    def test_calculate_total_with_multiple_items(self):
        order = Order()
        order.add_item(MenuItem("Burger", 10.00, "Entrees", 5))
        order.add_item(MenuItem("Soda", 5.00, "Drinks", 3))
        assert order.calculate_total() == 15.00

    def test_order_total_is_zero_when_empty(self):
        order = Order()
        assert order.calculate_total() == 0.0

    def test_add_item_increases_count(self):
        order = Order()
        assert len(order.items) == 0
        order.add_item(MenuItem("Fries", 3.50, "Sides", 4))
        assert len(order.items) == 1


# --- Customer Tests ---

class TestCustomer:
    def test_new_customer_is_not_verified(self):
        customer = Customer("Bob")
        assert customer.is_verified() is False

    def test_customer_is_verified_after_order(self):
        customer = Customer("Alice")
        order = Order()
        order.add_item(MenuItem("Burger", 8.99, "Entrees", 5))
        customer.add_to_history(order)
        assert customer.is_verified() is True

    def test_purchase_history_tracks_orders(self):
        customer = Customer("Carol")
        order1 = Order()
        order2 = Order()
        customer.add_to_history(order1)
        customer.add_to_history(order2)
        assert len(customer.purchase_history) == 2
