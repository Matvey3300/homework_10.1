def filter_by_state(spisok: list, state="EXECUTED") -> list:
    """Функция возвращает список, удовлетворяющий условия state."""
    return list(filter(lambda item: item["state"] == state, spisok))


def sort_by_date(spisok: list, parametr=True) -> list:
    """Функция возвращает отсортированный список по дате."""
    return sorted(spisok, key=lambda item: item["date"], reverse=parametr)

