import re
from typing import Any, Literal

from src import dataframe, masks, processing, services, utils, widget

_ACCOUNT_PATTERN = re.compile(r"Счет", re.IGNORECASE)


def main() -> None:
    print("""
    Привет! Добро пожаловать в программу работы с банковскими транзакциями.
    Выберите необходимый пункт меню:
    1. Получить информацию о транзакциях из JSON-файла
    2. Получить информацию о транзакциях из CSV-файла
    3. Получить информацию о транзакциях из XLSX-файла
    """)

    while True:
        try:
            menu_choice = int(input())
        except ValueError:
            print("Необходимо выбрать 1, 2 или 3")
            continue
        if menu_choice in (1, 2, 3):
            break
        print("Необходимо выбрать 1, 2 или 3")

    my_data: list[dict[str, Any]] = []

    if menu_choice == 1:
        print("Для обработки выбран JSON-файл")
        my_data = utils.data_json("../data/operations.json")

    elif menu_choice == 2:
        print("Для обработки выбран CSV-файл")
        my_data = dataframe.df_transactions_csv()

    elif menu_choice == 3:
        print("Для обработки выбран XLSX-файл")
        my_data = dataframe.df_transactions_xlsx()

    print(
        "Введите статус, по которому необходимо выполнить фильтрацию. Доступные для фильтровки статусы: "
        "EXECUTED, CANCELED, PENDING"
    )
    raw = input()
    status = raw.upper()
    while status not in ["EXECUTED", "CANCELED", "PENDING"]:
        print(f"Статус операции {status} недоступен.")
        raw = input(
            "Введите статус, по которому необходимо выполнить фильтрацию."
            "Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING"
        )
        status = raw.upper()

    selected_data = [x for x in my_data if x.get("state") == status]

    print("Отсортировать операции по дате? Да/Нет")
    raw = input()
    answer = raw.lower()
    while answer not in ["да", "нет"]:
        raw = input("Отсортировать операции по дате? Да/Нет")
        answer = raw.lower()

    if answer == "да":
        print("Отсортировать по возрастанию или по убыванию?")
        raw = input()
        sort_direction = raw.lower()
        while sort_direction not in ["по возрастанию", "по убыванию"]:
            raw = input("Отсортировать по возрастанию или по убыванию?")
            sort_direction = raw.lower()

        if sort_direction == "по возрастанию":
            selected_data = processing.sort_by_date(selected_data, date_reverse=False)
        else:
            selected_data = processing.sort_by_date(selected_data)

    print("Выводить только рублевые транзакции? Да/Нет")
    raw = input()
    answer = raw.lower()
    while answer not in ["да", "нет"]:
        raw = input("Выводить только рублевые транзакции? Да/Нет")
        answer = raw.lower()

    filter_data = selected_data
    if answer == "да":
        filter_data = [x for x in selected_data if x["operationAmount"]["currency"]["code"] == "RUB"]

    print("Отфильтровать список транзакций по определенному слову в описании? Да/Нет")
    raw = input()
    answer = raw.lower()
    while answer not in ["да", "нет"]:
        raw = input("Отфильтровать список транзакций по определенному слову в описании? Да/Нет")
        answer = raw.lower()

    if answer == "да":
        print("По какому слову отфильтровать список транзакций")
        word = input()
        filter_data = services.process_bank_search(filter_data, word)

    if not filter_data:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
    else:
        print("Распечатываю итоговый список транзакций...")
        _final_question(filter_data)


def _final_question(my_data: list[dict[str, Any]]) -> None:
    """Функция вывода количества итераций в отфильтрованном списке с последующим выводом данных"""
    print(f"Всего банковских операций в выборке: {len(my_data)}\n")
    blocks = []
    for one_data in my_data:
        date_obj = widget.get_data(one_data["date"])
        description_obj = one_data["description"]
        amount_obj = one_data["operationAmount"]["amount"]
        try:
            to_obj = _format_account(one_data, "to")
            if one_data.get("from") is not None:
                from_obj = _format_account(one_data, "from")
            else:
                from_obj = None
        except ValueError as e:
            print(f"Ошибка в данных: {e}")
            continue

        if one_data.get("from") is None:
            transaction_info = (
                f"{date_obj} {description_obj}\n{to_obj}\nСумма: {amount_obj} "
                f'{one_data["operationAmount"]["currency"]["name"]}'
            )
        else:
            transaction_info = (
                f"{date_obj} {description_obj}\n{from_obj} -> {to_obj}\nСумма: {amount_obj} "
                f'{one_data["operationAmount"]["currency"]["name"]}'
            )
        blocks.append(transaction_info)
    print("\n".join(blocks))


def _format_account(data: dict[str, Any], obj: Literal["from", "to"]) -> str:
    """Функция форматирования сведений о карте и счете"""
    string_transaction = data.get(obj)
    if string_transaction is None:
        raise ValueError(f"Нет поля {obj!r} в транзакции")
    list_transaction = string_transaction.split()
    search_word = _ACCOUNT_PATTERN.search(string_transaction)
    if search_word is None:
        number_masking = masks.get_mask_card_number(list_transaction[-1])
    else:
        number_masking = masks.get_mask_account(list_transaction[-1])
    list_transaction[-1] = number_masking
    return " ".join(list_transaction)


if __name__ == "__main__":
    main()
