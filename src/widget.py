from datetime import datetime

from .masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card: str) -> str:
    """
    Маскирует номер карты или счёта, сохраняя название.

    Примеры:
        "Visa Platinum 7000792289606361" -> "Visa Platinum 7000 79** **** 6361"
        "Maestro 7000792289606361" -> "Maestro 7000 79** **** 6361"
        "Счет 73654108430135874305" -> "Счет **4305"
    """
    name, number = account_card.rsplit(" ", 1)

    if name.strip().lower() == "счет":
        return f"{name} {get_mask_account(number)}"

    return f"{name} {get_mask_card_number(number)}"


def get_date(date_string: str) -> str:
    """
    Преобразует дату из формата ISO в формат ДД.ММ.ГГГГ.

    Пример:
        "2024-03-11T02:26:18.671407" -> "11.03.2024"
    """
    return datetime.fromisoformat(date_string).strftime("%d.%m.%Y")
