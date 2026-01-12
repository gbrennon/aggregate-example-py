from typing import List
from .order_item import OrderItem


class Order:
    def __init__(self, order_items: List[OrderItem] = None) -> None:
        self._items: List[OrderItem] = [item.copy() for item in order_items] if order_items else []

    def add_item(self, item: OrderItem) -> None:
        self._items.append(item.copy())

    def __repr__(self) -> str:
        return f"Order(items={self.items})"

    @property
    def items(self) -> List[OrderItem]:
        return [item.copy() for item in self._items]
