# Commerce — e-commerce ядро (ООП)

Учебный проект: ядро интернет-магазина на ООП.

## Функционал

- `Product` — товар (`name`, `description`, `price`, `quantity`).
- `Category` — категория (`name`, `description`, `products` — список `Product`).
- Классовые счётчики `Category.category_count` и `Category.product_count`
  заполняются автоматически при инициализации объектов.
- `load_from_json(path)` — загрузка категорий и товаров из JSON в объекты.

## Установка

```bash
poetry install
