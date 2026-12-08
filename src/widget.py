"""Функции для виджета банковских операций."""

from datetime import datetime

from .masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card: str) -> str:
    """Маскирует номер карты или счёта, сохраняя название.

    Args:
        account_card: Строка с названием и номером карты или счёта,
            например ``"Visa Platinum 7000792289606361"``
            или ``"Счет 73654108430135874305"``.

    Returns:
        Строка с исходным названием и замаскированным номером.

    Raises:
        ValueError: Если строку не удалось разделить на название и номер.
    """
    try:
        account_card_title, account_card_number = account_card.rsplit(" ", 1)
    except ValueError as error:
        raise ValueError(
            "Строка должна содержать название и номер карты или счёта"
        ) from error

    is_account = account_card_title.strip().lower() == "счет"
    masked_number = (
        get_mask_account(account_card_number)
        if is_account
        else get_mask_card_number(account_card_number)
    )

    return f"{account_card_title} {masked_number}"


def get_date(date_string: str) -> str:
    """Преобразует дату из ISO-формата в формат ``ДД.ММ.ГГГГ``.

    Args:
        date_string: Дата в формате ``2024-03-11T02:26:18.671407``.

    Returns:
        Дата в формате ``11.03.2024``.
    """
    return datetime.fromisoformat(date_string).strftime("%d.%m.%Y")
