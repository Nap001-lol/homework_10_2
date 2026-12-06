import re
from collections import Counter


def process_bank_search(data: list[dict], search: str) -> list[dict]:
    """функция, которая принимает список словарей с данными о банковских операциях и строку поиска, а возвращает
    список словарей, у которых в описании есть данная строка."""
    if not search:
        return []
    pattern = re.compile(re.escape(search), re.IGNORECASE)
    return [x for x in data if pattern.search(str(x.get("description", "")))]


def process_bank_operations(data: list[dict], categories: list[str]) -> dict[str, int]:
    """Функция, которая принимает список словарей с данными о банковских операциях и список категорий операций,
    а возвращает словарь, в котором ключи — это названия категорий, а значения — это количество операций
    в каждой категории."""
    descriptions = [str(op.get("description", "")) for op in data]

    result = {}
    for category in categories:

        count = sum(1 for desc in descriptions if re.search(re.escape(category), desc, re.IGNORECASE))
        result[category] = count

    return result


if __name__ == "__main__":
    my_data = [
        {
            "id": 633268359,
            "state": "EXECUTED",
            "date": "2019-07-12T08:11:47.735774",
            "operationAmount": {"amount": "2631.44", "currency": {"name": "руб.", "code": "RUB"}},
            "description": "Перевод организации",
            "from": "Visa Gold 3589276410671603",
            "to": "Счет 96292138399386853355",
        },
        {
            "id": 988276204,
            "state": "EXECUTED",
            "date": "2018-02-22T00:40:19.984219",
            "operationAmount": {"amount": "71771.90", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод организации",
            "from": "MasterCard 4956649687637418",
            "to": "Счет 90562872508279542248",
        },
        {
            "id": 888407131,
            "state": "EXECUTED",
            "date": "2019-09-29T14:25:28.588059",
            "operationAmount": {"amount": "45849.53", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод со счета на счет",
            "from": "Счет 35421428450077339637",
            "to": "Счет 46723050671868944961",
        },
        {
            "id": 634356296,
            "state": "EXECUTED",
            "date": "2018-01-21T01:10:28.317704",
            "operationAmount": {"amount": "96900.90", "currency": {"name": "руб.", "code": "RUB"}},
            "description": "Перевод со счета на счет",
            "from": "Счет 33407225454123927865",
            "to": "Счет 79619011266276091215",
        },
        {
            "id": 34148726,
            "state": "EXECUTED",
            "date": "2018-11-23T23:52:36.999661",
            "operationAmount": {"amount": "79428.73", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод с карты на карту",
            "from": "Visa Platinum 5355133159258236",
            "to": "Maestro 8045769817179061",
        },
        {
            "id": 970724427,
            "state": "CANCELED",
            "date": "2019-01-15T17:58:27.064377",
            "operationAmount": {"amount": "90688.44", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод организации",
            "from": "Visa Platinum 2241653116508487",
            "to": "Счет 26494285169417058486",
        },
        {
            "id": 104807525,
            "state": "EXECUTED",
            "date": "2019-06-01T06:46:16.803326",
            "operationAmount": {"amount": "60888.63", "currency": {"name": "руб.", "code": "RUB"}},
            "description": "Перевод с карты на счет",
            "from": "МИР 8201420097886664",
            "to": "Счет 35116633516390079956",
        },
        {
            "id": 550607912,
            "state": "EXECUTED",
            "date": "2018-07-31T12:25:32.579413",
            "operationAmount": {"amount": "34380.08", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод организации",
            "from": "MasterCard 8532498887072395",
            "to": "Счет 44238164562083919420",
        },
        {
            "id": 608117766,
            "state": "CANCELED",
            "date": "2018-10-08T09:05:05.282282",
            "operationAmount": {"amount": "77302.31", "currency": {"name": "USD", "code": "USD"}},
            "description": "Перевод с карты на счет",
            "from": "Visa Gold 6527183396477720",
            "to": "Счет 38573816654581789611",
        },
    ]
    print(
        process_bank_operations(
            my_data, ["Перевод с карты на счет", "Перевод организации", "Перевод со счета на счет"]
        )
    )
