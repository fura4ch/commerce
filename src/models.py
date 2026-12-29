"""Модели интернет-магазина: товары и категории."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, cast


class Product:
    """Товар: имя, описание, цена, количество на складе."""

    name: str
    description: str
    quantity: int

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self.__price:
            answer = input("Понизить цену? (y/n): ")
            if answer.lower() != "y":
                return
        self.__price = new_price

    @classmethod
    def new_product(
        cls,
        data: dict[str, Any],
        products_list: list[Product] | None = None,
    ) -> Product:
        if products_list is not None:
            for product in products_list:
                if product.name == data["name"]:
                    product.quantity += data["quantity"]
                    product.price = max(product.price, data["price"])
                    return product
        return cls(
            name=data["name"],
            description=data["description"],
            price=data["price"],
            quantity=data["quantity"],
        )

    def __repr__(self) -> str:
        return (
            f"Product(name={self.name!r}, description={self.description!r}, "
            f"price={self.__price}, quantity={self.quantity})"
        )


class Category:
    """Категория: имя, описание и список товаров."""

    category_count: int = 0
    product_count: int = 0

    name: str
    description: str

    def __init__(
        self, name: str, description: str, products: list[Product]
    ) -> None:
        self.name = name
        self.description = description
        self.__products = products
        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product: Product) -> None:
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        return "".join(
            f"{p.name}, {int(p.price)} руб. Остаток: {p.quantity} шт.\n"
            for p in self.__products
        )

    def __repr__(self) -> str:
        return (
            f"Category(name={self.name!r}, description={self.description!r}, "
            f"products={len(self.__products)})"
        )


def load_from_json(path: str | Path) -> list[Category]:
    """Загружает категории и товары из JSON-файла и создаёт объекты."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    data = cast(list[dict[str, Any]], raw)
    categories: list[Category] = []
    for item in data:
        products = [
            Product(
                name=product["name"],
                description=product["description"],
                price=product["price"],
                quantity=product["quantity"],
            )
            for product in item["products"]
        ]
        categories.append(
            Category(
                name=item["name"],
                description=item["description"],
                products=products,
            )
        )
    return categories
