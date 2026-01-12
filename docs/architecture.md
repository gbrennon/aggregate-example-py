# Architecture Overview

## Aggregate Root Pattern

The `Order` aggregate root ensures that all business logic and invariants are enforced within the aggregate boundary.

### Key Components

- **Order**: The aggregate root that maintains consistency of its items.
- **OrderItem**: Value objects that are part of the `Order`'s invariant.

### Defensive Copying

To prevent external mutation, we use defensive copying in the `Order` constructor and `add_item` method:

```python
class Order:
    def __init__(self, order_items: List[OrderItem] = None) -> None:
        self._items: List[OrderItem] = [item.copy() for item in order_items] if order_items else []

    def add_item(self, item: OrderItem) -> None:
        self._items.append(item.copy())
```

### Benefits

- **Encapsulation**: Prevents external code from modifying the aggregate's state directly.
- **Consistency**: Ensures all business rules are applied when items are added or modified.
- **Predictability**: Makes the system's behavior more predictable and easier to reason about.
