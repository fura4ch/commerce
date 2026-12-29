# Commerce — e-commerce ядро (ООП)

Учебный проект: ядро интернет-магазина на ООП.

## Функционал

- `Product` — товар (`name`, `description`, `price`, `quantity`).
- `Category` — категория (`name`, `description`, `products` — список `Product`).
- Классовые счётчики `Category.category_count` и `Category.product_count`
  заполняются автоматически при инициализации объектов.
- `load_from_json(path)` — загрузка категорий и товаров из JSON в объекты.

### Инкапсуляция

- `Category.products` — приватный список товаров, доступ через геттер
  `@property products` (строка формата `"Название, X руб. Остаток: X шт.\n"`).
- `Category.add_product(product)` — добавление товара в категорию, увеличивает `product_count`.
- `Product.new_product(data, products_list=None)` — создание товара из словаря;
  при передаче списка ищет дубликат по имени (складывает `quantity`, берёт максимальную цену).
- `Product.price` — приватный атрибут с геттером и сеттером: проверка на `<= 0`
  (сообщение «Цена не должна быть нулевая или отрицательная»), при понижении цены —
  подтверждение через `input` (`y`/`n`).

## Установка

```bash
poetry install