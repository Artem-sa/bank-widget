# Bank Widget

Виджет для личного кабинета клиента банка, который показывает
несколько последних успешных банковских операций.

## Цель проекта

Подготовить на бэкенде данные для отображения в новом виджете:
маскировать номера карт и счетов, форматировать даты,
фильтровать и сортировать список операций.

## Установка

Проект использует [Poetry](https://python-poetry.org/).

```bash
# Клонируем репозиторий
git clone git@github.com:<username>/bank-widget.git
cd bank-widget

# Устанавливаем зависимости
poetry install

# Активируем виртуальное окружение
poetry shell
```

## Функциональность

### Маскировка (`src/masks.py`)

- `get_mask_card_number(card_number: str) -> str` — маскирует номер
  банковской карты (`7000792289606361` → `7000 79** **** 6361`).
- `get_mask_account(account_number: str) -> str` — маскирует номер
  банковского счёта (`73654108430135874305` → `**4305`).

### Виджет (`src/widget.py`)

- `mask_account_card(account_card: str) -> str` — принимает строку с
  типом и номером карты/счёта, возвращает строку с замаскированным
  номером.
- `get_date(date_string: str) -> str` — преобразует дату из ISO-формата
  в `ДД.ММ.ГГГГ`.

### Обработка данных (`src/processing.py`)

- `filter_by_state(operations, state="EXECUTED")` — фильтрует операции
  по ключу `state`.
- `sort_by_date(operations, reverse=True)` — сортирует операции по
  ключу `date` (по умолчанию — по убыванию).

## Примеры использования

```python
from src.masks import get_mask_account, get_mask_card_number
from src.widget import get_date, mask_account_card
from src.processing import filter_by_state, sort_by_date

# Маскировка
print(get_mask_card_number("7000792289606361"))  # 7000 79** **** 6361
print(get_mask_account("73654108430135874305"))  # **4305

# Виджет
print(mask_account_card("Visa Platinum 7000792289606361"))
# Visa Platinum 7000 79** **** 6361
print(mask_account_card("Счет 73654108430135874305"))
# Счет **4305
print(get_date("2024-03-11T02:26:18.671407"))  # 11.03.2024

# Фильтрация и сортировка
operations = [
    {"id": 1, "state": "EXECUTED", "date": "2024-03-11T02:26:18"},
    {"id": 2, "state": "CANCELED", "date": "2024-01-01T10:00:00"},
    {"id": 3, "state": "EXECUTED", "date": "2024-02-15T12:00:00"},
]
print(filter_by_state(operations))
# [{'id': 1, ...}, {'id': 3, ...}]

print([op["id"] for op in sort_by_date(operations)])
# [1, 3, 2]
```

## Разработка

Проект ведётся по GitFlow:

- `main` — стабильные релизы;
- `develop` — текущая разработка;
- `feature/*` — новые функции.

Проверка качества кода:

```bash
poetry run isort src
poetry run black src
poetry run flake8 src
poetry run mypy src
```

## Лицензия

MIT
