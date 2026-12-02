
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
    assert category.products == products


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

    assert category.products == []
    assert Category.category_count == 1
    assert Category.product_count == 0


def test_main_script_runs(capsys):
    main_path = Path(__file__).resolve().parents[1] / "main.py"

    runpy.run_path(str(main_path), run_name="__main__")

    output = capsys.readouterr().out

    assert output.endswith("2\n4\n")


def test_counters_accessible_through_category_instance(products):
    category = Category(
        "Электроника",
        "Электронные устройства",
        products
    )

    assert category.category_count == 1
    assert category.product_count == 2
