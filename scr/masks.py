from typing import Union


def get_mask_card_number(number_card: Union[str, int]) -> str:
    """Функция возвращает маску номера карты"""
    return f"{str(number_card)[0:4]} {str(number_card)[4:6]}** **** {str(number_card)[12:]}"


def get_mask_account(account_number: Union[str, int]) -> str:
    """Функция возвращает маску номера счета"""
    return f"**{str(account_number)[-4:]}"


if __name__ == "__main__":
    flag = False
    while flag is False:
        data_user = input()
        if len(data_user) == 16:
            print(get_mask_card_number(data_user))
            flag = True
        elif len(data_user) == 20:
            print(get_mask_account(data_user))
            flag = True
        else:
            print("Некорректные данные! Введи правильный номер карты или номер счета!")

print("Cтрока для Git")
