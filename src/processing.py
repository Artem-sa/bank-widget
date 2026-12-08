"""Функции обработки списка банковских операций."""

from typing import Any

Operation = dict[str, Any]


def filter_by_state(
    operations: list[Operation],
    state: str = "EXECUTED",
) -> list[Operation]:
    """Фильтрует операции по значению ключа ``state``.

    Args:
        operations: Список словарей с данными об операциях.
        state: Значение ключа ``state`` для фильтрации.
            По умолчанию — ``"EXECUTED"``.

    Returns:
        Новый список операций, у которых ``state`` совпадает с заданным.
        Исходный список не изменяется.
    """
    return [operation for operation in operations if operation.get("state") == state]


def sort_by_date(
    operations: list[Operation],
    reverse: bool = True,
) -> list[Operation]:
    """Сортирует операции по ключу ``date``.

    Args:
        operations: Список словарей с данными об операциях.
        reverse: Порядок сортировки. ``True`` — по убыванию (по умолчанию),
            ``False`` — по возрастанию.

    Returns:
        Новый список, отсортированный по дате. Исходный список не изменяется.
    """
    return sorted(
        operations,
        key=lambda operation: operation.get("date", ""),
        reverse=reverse,
    )
