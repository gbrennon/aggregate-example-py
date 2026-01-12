# Domain Layer Implementation

This document explains the implementation of the domain layer in the project.

## OrderItem Class

The `OrderItem` class represents an item in an order. It is implemented in `src/aggregate_example_py/domain/order_item.py`.

### Attributes
- `id`: int - Unique identifier for the order item.
- `product_name`: str - Name of the product.
- `quantity`: int - Quantity of the product.
- `price`: float - Price of the product.

### Methods
- `__init__(self, id: int, product_name: str, quantity: int, price: float) -> None`: Constructor to initialize the order item.
- `__repr__(self) -> str`: Returns a string representation of the order item.

## Order Class

The `Order` class represents an order and contains a list of `OrderItem` objects. It is implemented in `src/aggregate_example_py/domain/order.py`.

### Attributes
- `_items`: List[OrderItem] - Internal list of order items.

### Methods
- `__init__(self) -> None`: Constructor to initialize an empty list of order items.
- `add_item(self, item: OrderItem) -> None`: Adds an order item to the list.
- `items(self) -> List[OrderItem]`: Property to return a defensive copy of the list of order items to prevent external modification.

### Defensive Copying

To prevent external modification of `OrderItem` instances, the `items` property returns a list of copies of the internal `OrderItem` objects. This ensures that the internal state of the `Order` class cannot be altered by external code, maintaining proper encapsulation.

## Type Hints

Type hints are used throughout the classes to ensure type safety and improve code readability.
