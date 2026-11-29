def get_mask_card_number(card_number: str) -> str:
    """
    Маскирует номер банковской карты.

    Пример:
        7000792289606361 -> 7000 79** **** 6361
    """
    # Убираем возможные пробелы
    clean = card_number.replace(" ", "")
    if len(clean) != 16:
        raise ValueError("Номер карты должен содержать 16 цифр")
    return f"{clean[:4]} {clean[4:6]}** **** {clean[-4:]}"


def get_mask_account(account_number: str) -> str:
    """
    Маскирует номер банковского счета.

    Пример:
        73654108430135874305 -> **4305
    """
    clean = account_number.replace(" ", "")
    if len(clean) < 4:
        raise ValueError("Номер счета должен содержать минимум 4 цифры")
    return f"**{clean[-4:]}"
