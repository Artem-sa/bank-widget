"""Функции маскировки банковских реквизитов."""


def get_mask_card_number(card_number: str) -> str:
    """Маскирует номер банковской карты.

    Args:
        card_number: Номер карты из 16 цифр. Пробелы допускаются.

    Returns:
        Номер в формате ``7000 79** **** 6361``.

    Raises:
        ValueError: Если после удаления пробелов длина не равна 16.
    """
    normalized_card_number = card_number.replace(" ", "")
    if len(normalized_card_number) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр")

    return (
        f"{normalized_card_number[:4]} "
        f"{normalized_card_number[4:6]}** **** "
        f"{normalized_card_number[-4:]}"
    )


def get_mask_account(account_number: str) -> str:
    """Маскирует номер банковского счёта.

    Args:
        account_number: Номер счёта. Пробелы допускаются.

    Returns:
        Номер в формате ``**4305``.

    Raises:
        ValueError: Если после удаления пробелов меньше 4 цифр.
    """
    normalized_account_number = account_number.replace(" ", "")
    if len(normalized_account_number) < 4:
        raise ValueError("Номер счёта должен содержать минимум 4 цифры")

    return f"**{normalized_account_number[-4:]}"
