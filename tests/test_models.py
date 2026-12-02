
import runpy
from pathlib import Path

import pytest

from models import Category, Product


@pytest.fixture(autouse=True)
def reset_counters():
    """Сбрасывает счетчики перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def product():
    """Создает тестовый товар."""
    return Product(
        "Телефон",
        "Смартфон",
        50000.0,
        10
    )


@pytest.fixture
def products():
    """Создает список тестовых товаров."""
    return [
        Product("Телефон", "Смартфон", 50000.0, 10),
        Product("Ноутбук", "Компьютер", 80000.0, 5)
    ]


def test_product_init(product):
    assert product.name == "Телефон"
    assert product.description == "Смартфон"
    assert product.price == 50000.0
    assert product.quantity == 10


def test_category_init(products):
    category = Category(
        "Электроника",
        "Электронные устройства",
        products
    )

    assert category.name == "Электроника"
    assert category.description == "Электронные устройства"
    assert category.products == (
        "Телефон, 50000.0 руб. Остаток: 10 шт.\n"
        "Ноутбук, 80000.0 руб. Остаток: 5 шт.\n"
    )


def test_category_count(products):
    Category("Первая", "Описание", products)
    Category("Вторая", "Описание", [])

    assert Category.category_count == 2


def test_product_count(products):
    Category("Первая", "Описание", products)
    Category("Вторая", "Описание", [products[0]])

    assert Category.product_count == 3


def test_empty_category():
    category = Category("Пустая", "Без товаров", [])

    assert category.products == ""
    assert Category.category_count == 1
    assert Category.product_count == 0


def test_add_product(products):
    category = Category(
        "Электроника",
        "Электронные устройства",
        products
    )

    new_product = Product(
        "Планшет",
        "Планшет для работы",
        40000.0,
        3
    )

    result = category.add_product(new_product)

    assert result is None
    assert category.products.endswith(
        "Планшет, 40000.0 руб. Остаток: 3 шт.\n"
    )
    assert Category.product_count == 3


def test_new_product():
    product_data = {
        "name": "Телефон",
        "description": "Смартфон",
        "price": 50000.0,
        "quantity": 10
    }

    product = Product.new_product(product_data)

    assert isinstance(product, Product)
    assert product.name == "Телефон"
    assert product.description == "Смартфон"
    assert product.price == 50000.0
    assert product.quantity == 10


def test_price_setter_positive(product):
    product.price = 800

    assert product.price == 800


@pytest.mark.parametrize("new_price", [0, -100])
def test_price_setter_invalid(product, new_price, capsys):
    old_price = product.price

    product.price = new_price

    captured = capsys.readouterr()

    assert product.price == old_price
    assert captured.out.strip() == (
        "Цена не должна быть нулевая или отрицательная"
    )


def test_main_script_runs(capsys):
    main_path = Path(__file__).resolve().parents[1] / "main.py"

    runpy.run_path(str(main_path), run_name="__main__")

    output = capsys.readouterr().out

    assert "Цена не должна быть нулевая или отрицательная" in output
    assert output.endswith("800\n")


def test_counters_accessible_through_category_instance(products):
    category = Category(
        "Электроника",
        "Электронные устройства",
        products
    )

    assert category.category_count == 1
    assert category.product_count == 2
