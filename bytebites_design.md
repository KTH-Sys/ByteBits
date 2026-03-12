# ByteBites UML Class Diagram

```
+------------------+
|    Customer      |
+------------------+
| - name: str      |
| - purchase_history: list[Order] |
+------------------+
| + is_verified(): bool           |
| + add_to_history(order: Order)  |
+------------------+

+------------------+
|    MenuItem      |
+------------------+
| - name: str      |
| - price: float   |
| - category: str  |
| - popularity: int |
+------------------+

+---------------------------+
|         Menu              |
+---------------------------+
| - items: list[MenuItem]   |
+---------------------------+
| + add_item(item: MenuItem)           |
| + filter_by_category(cat: str): list[MenuItem] |
| + sort_by_price(): list[MenuItem]    |
| + sort_by_popularity(): list[MenuItem] |
+---------------------------+

+---------------------------+
|         Order             |
+---------------------------+
| - items: list[MenuItem]   |
+---------------------------+
| + add_item(item: MenuItem)           |
| + calculate_total(): float           |
+---------------------------+
```

## Relationships

- **Customer** → **Order**: A customer has zero or more orders in their purchase history.
- **Order** → **MenuItem**: An order contains one or more menu items.
- **Menu** → **MenuItem**: A menu holds a collection of menu items.
