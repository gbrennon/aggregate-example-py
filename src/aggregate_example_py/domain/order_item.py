from typing import Optional


class OrderItem:
    def __init__(
        self,
        id: int,
        product_name: str,
        quantity: int,
        price: float,
    ) -> None:
        self.id = id
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

    def __repr__(self) -> str:
        return f"OrderItem(id={self.id}, product_name='{self.product_name}', quantity={self.quantity}, price={self.price})"

    def copy(self) -> "OrderItem":
        return OrderItem(self.id, self.product_name, self.quantity, self.price)
