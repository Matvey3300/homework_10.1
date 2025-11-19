import re

from masks import get_mask_account, get_mask_card_number


def mask_account_card(data_user: str) -> str:
    """Функция, которая возвращает замаскированный номер счета или карты!"""
    result = data_user.split()
    number = data_user[-1]
    if len(number) == 16:
        number = get_mask_account(number)
        result[-1] = number
    elif len(number) == 20:
        number = get_mask_account(number)
        result[-1] = number
    else:
        return "Введены некорректные данные!"
    return " ".join(result)


def get_date(date_user: str) -> str:
    """Функция возвращает дату в нужном формате!"""
    result_date = re.split("-|,|:|.\n", date_user)
    return f"{result_date[2][:2]}.{result_date[1]}.{result_date[0]}"
