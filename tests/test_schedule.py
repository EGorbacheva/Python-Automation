import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest


def generate_week_schedule(days_ahead: int = 7, tz: str = "Europe/Helsinki") -> list[tuple[str, str, str]]:
    """
    Генерирует расписание на несколько дней вперёд с учётом часового пояса.

    Для каждого дня формируется кортеж из трёх элементов:
    - сокращённое название дня недели (Mo, Tu, We, Th, Fr, Sa, Su);
    - дата в формате DD/MM;
    - строка с временем работы или значением "Closed" для выходных.

    Логика работы:
    - отсчёт начинается с текущей даты в указанном часовом поясе;
    - для будних дней (понедельник–пятница) время работы фиксировано:
      "00:05–22:55";
    - для выходных (суббота и воскресенье) возвращается "Closed";
    - количество дней определяется параметром `days_ahead`.


    :param days_ahead: Количество дней вперёд, для которых нужно сгенерировать
                       расписание (по умолчанию 7).
    :param tz: Часовой пояс в формате IANA (например, "Europe/Helsinki").
    :return: Список кортежей вида (день_недели, дата, время_работы).
    """
    day_names = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
    today = datetime.now(ZoneInfo(tz)).date()
    lst = []
    for i in range(days_ahead):
        d = today + timedelta(days=i)
        wd = d.weekday()  # 0..6
        day_abbr = day_names[wd]
        date_str = d.strftime("%d/%m")
        time_str = "Closed" if wd >= 5 else "00:05–22:55"
        lst.append((day_abbr, date_str, time_str))
    return lst


@pytest.mark.parametrize(
    "days_ahead, schedule",
    [
        (3, [("Sa", "14/02", "Closed"), ("Su", "15/02", "Closed"), ("Mo", "16/02", "00:05–22:55")]),
        (2, [("Sa", "14/02", "Closed"), ("Su", "15/02", "Closed")]),
    ],
)
def test_generate_week_schedule(days_ahead, schedule):
    result = generate_week_schedule(days_ahead)
    assert result == schedule


def test_day_names():
    result = generate_week_schedule()
    assert [days[0] for days in result] == ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]


def test_day_format():
    result = generate_week_schedule()
    day = [day[1] for day in result]
    assert re.search(r"\d{2}/\d{2}", str(day))


def test_time_str():
    result = generate_week_schedule()
    time = [time[2] for time in result]
    assert time == ["Closed", "Closed", "Closed", "Closed", "Closed", "Closed", "Closed"]


def test_schedule_type():
    result = generate_week_schedule()
    assert type(result) is list
