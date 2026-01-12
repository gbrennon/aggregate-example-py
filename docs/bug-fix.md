# Bug Fix: External Mutation of OrderItems

## Issue Description

The original implementation of the `Order` aggregate allowed external entities to modify `OrderItem` instances directly,
which violated encapsulation and could lead to inconsistent domain state.

### Code Before Fix

```python
class OrderItem:
    def __init__(self, id: int, product_name: str, quantity: int, price: float):
        self.id = id
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

class Order:
    def __init__(self):
        self._items: List[OrderItem] = []

    def add_item(self, item: OrderItem) -> None:
        self._items.append(item)  # Direct reference, allows external mutation
```

### Why It's Bad

- **Encapsulation Breach**: External code could modify order items after they were added to the order.
- **Domain Invariant Violation**: Business rules protecting order state could be bypassed.
- **Concurrency Risks**: In a distributed system, unauthorized modifications could lead to race conditions.

## Solution

Implemented defensive copying and proper encapsulation to prevent external mutation.

### Code After Fix

```python
class OrderItem:
    def copy(self) -> "OrderItem":
        return OrderItem(self.id, self.product_name, self.quantity, self.price)

class Order:
    def __init__(self, order_items: List[OrderItem] = None) -> None:
        self._items: List[OrderItem] = [item.copy() for item in order_items] if order_items else []

    def add_item(self, item: OrderItem) -> None:
        self._items.append(item.copy())  # Defensive copy prevents external mutation
```

## Benefits

- **State Integrity**: The order's items cannot be modified externally after being added.
- **Encapsulation Preserved**: Domain logic remains protected within the aggregate boundaries.
- **Thread Safety**: Reduces risk of race conditions in concurrent environments.
