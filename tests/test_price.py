import re

import pytest


def format_price(price: str) -> str:
    """
    Форматирует строковое представление цены в человекочитаемый вид.

    Функция:
    - пытается преобразовать входное значение в число (`float`);
    - округляет значение до двух знаков после запятой;
    - разделяет целую часть на группы по три цифры с пробелом;
    - всегда использует точку как десятичный разделитель.

    Если входное значение нельзя преобразовать в число (например, это
    не строка или строка не является числом), функция возвращает его
    без изменений.

    :param price: Цена в виде строки, содержащей числовое значение.
    :return: Отформатированная строка цены или исходное значение,
             если форматирование невозможно.
    """

    try:
        price_float = float(price)
        price_str = f"{price_float:.2f}"
        integer_part, decimal_part = price_str.split(".")
        formatted_parts = []
        for i in range(len(integer_part), 0, -3):
            start = max(0, i - 3)
            formatted_parts.insert(0, integer_part[start:i])
        return " ".join(formatted_parts) + "." + decimal_part
    except (ValueError, AttributeError):
        return price


@pytest.mark.parametrize(
    "param_price, price",
    [("1234", "1 234.00"), ("1234567.8", "1 234 567.80"), ("99.999", "100.00"), ("abc", "abc"), ("None", "None")],
)
def test_format_price(param_price, price):
    result = format_price(param_price)
    assert result == price


def test_type_str():
    price = format_price("1234")
    assert type(price) is str


def test_price_comma_divider():
    price = format_price("1234")
    assert re.search(",", price)


def test_price_divider():
    price = format_price("123456")
    assert re.search(r"\d{3} \d{3}.\d{2}", price)


def test_failed_format():
    price = format_price("abc")
    assert price == "abc"
