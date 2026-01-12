from typing import List
from .order_item import OrderItem


class Order:
    def __init__(self) -> None:
        self._items: List[OrderItem] = []

    def add_item(self, item: OrderItem) -> None:
        self._items.append(item)

    @property
    def items(self) -> List[OrderItem]:
        return self._items
