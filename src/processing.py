from typing import Any, Optional

# Псевдоним для удобства: операция — это словарь с произвольными значениями
Operation = dict[str, Any]


def filter_by_state(
    operations: list[Operation],
    state: str = "EXECUTED",
) -> list[Operation]:
    """
    Фильтрует список банковских операций по значению ключа ``state``.

    :param operations: список словарей с данными об операциях.
    :param state: значение ключа ``state``, по которому нужно отфильтровать.
                  По умолчанию — ``"EXECUTED"``.
    :return: новый список словарей, у которых ``state`` совпадает с заданным.

    Пример:
        >>> ops = [
        ...     {"id": 1, "state": "EXECUTED"},
        ...     {"id": 2, "state": "CANCELED"},
        ... ]
        >>> filter_by_state(ops)
        [{'id': 1, 'state': 'EXECUTED'}]
    """
    return [op for op in operations if op.get("state") == state]


def sort_by_date(
    operations: list[Operation],
    reverse: bool = True,
) -> list[Operation]:
    """
    Сортирует список банковских операций по ключу ``date``.

    :param operations: список словарей с данными об операциях.
    :param reverse: порядок сортировки.
                    ``True`` — по убыванию (по умолчанию),
                    ``False`` — по возрастанию.
    :return: новый отсортированный список (исходный не изменяется).

    Пример:
        >>> ops = [
        ...     {"id": 1, "date": "2024-03-11T02:26:18"},
        ...     {"id": 2, "date": "2024-01-01T10:00:00"},
        ... ]
        >>> [op["id"] for op in sort_by_date(ops)]
        [1, 2]
    """
    return sorted(operations, key=lambda op: op.get("date", ""), reverse=reverse)
