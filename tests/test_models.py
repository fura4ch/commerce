"""Тесты для классов Product и Category."""

import pytest

from src.models import Category, Product, load_from_json


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    """Сбрасывает классовые счётчики перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def product() -> Product:
    return Product(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет, 200MP камера",
        price=180000.0,
        quantity=5,
    )


@pytest.fixture
def category(product: Product) -> Category:
    return Category(
        name="Смартфоны",
        description="Смартфоны для удобства жизни",
        products=[product],
    )


def test_product_init(product: Product) -> None:
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_category_init(category: Category, product: Product) -> None:
    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для удобства жизни"
    assert category.products == (
        "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт.\n"
    )


def test_category_count_increments() -> None:
    Category("A", "desc", [])
    Category("B", "desc", [])
    assert Category.category_count == 2


def test_product_count_increments() -> None:
    p1 = Product("P1", "d", 1.0, 1)
    p2 = Product("P2", "d", 2.0, 2)
    Category("A", "desc", [p1, p2])
    Category("B", "desc", [])
    assert Category.product_count == 2


def test_counters_accessible_from_instance_and_class(category: Category) -> None:
    assert category.category_count == Category.category_count == 1
    assert category.product_count == Category.product_count == 1


def test_load_from_json() -> None:
    categories = load_from_json("products.json")
    assert len(categories) == 2
    assert Category.category_count == 2
    assert Category.product_count == 4
    assert categories[0].name == "Смартфоны"
    assert isinstance(categories[0].products, str)
    assert "Samsung Galaxy C23 Ultra, 180000 руб. Остаток: 5 шт." in (
        categories[0].products
    )


def test_product_repr(product: Product) -> None:
    assert "Samsung Galaxy S23 Ultra" in repr(product)
    assert "180000.0" in repr(product)


def test_category_repr(category: Category) -> None:
    assert "Смартфоны" in repr(category)
    assert "products=1" in repr(category)


# --- Новая функциональность (14.2) ---


def test_add_product(category: Category, product: Product) -> None:
    new_product = Product("Iphone 15", "512GB", 210000.0, 8)
    category.add_product(new_product)
    assert "Iphone 15, 210000 руб. Остаток: 8 шт." in category.products
    assert Category.product_count == 2


def test_new_product_from_dict() -> None:
    product = Product.new_product(
        {
            "name": "Samsung Galaxy S23 Ultra",
            "description": "256GB, Серый цвет, 200MP камера",
            "price": 180000.0,
            "quantity": 5,
        }
    )
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_new_product_with_duplicate() -> None:
    existing = Product("Samsung Galaxy S23 Ultra", "desc", 180000.0, 5)
    duplicate = Product.new_product(
        {
            "name": "Samsung Galaxy S23 Ultra",
            "description": "desc",
            "price": 200000.0,
            "quantity": 3,
        },
        products_list=[existing],
    )
    assert duplicate is existing
    assert existing.quantity == 8
    assert existing.price == 200000.0


def test_price_getter(product: Product) -> None:
    assert product.price == 180000.0


def test_price_setter_positive(product: Product) -> None:
    product.price = 200000.0
    assert product.price == 200000.0


def test_price_setter_negative_or_zero(
    product: Product, capsys: pytest.CaptureFixture[str]
) -> None:
    product.price = -100
    assert product.price == 180000.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out

    product.price = 0
    assert product.price == 180000.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_price_setter_lower_decline(
    product: Product, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 100000.0
    assert product.price == 180000.0


def test_price_setter_lower_accept(
    product: Product, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 100000.0
    assert product.price == 100000.0
