import pytest

from src import main


def test_format_account_card() -> None:
    """Тест: успешное форматирование номера карты."""
    data = {"from": "Visa Platinum 7000792289606361"}
    result = main._format_account(data, "from")
    assert result == "Visa Platinum 7000 79** **** 6361"


def test_format_account_score() -> None:
    """Тест: успешное форматирование номера счета."""
    data = {"to": "Счет 73654108430135874305"}
    result = main._format_account(data, "to")
    assert result == "Счет **4305"


def test_format_account_missing_key() -> None:
    """Тест: выброс ValueError, если ключа нет в словаре."""
    data = {"from": ""}
    with pytest.raises(ValueError):
        main._format_account(data, "to")


def test_final_question_output(capsys: pytest.CaptureFixture) -> None:
    """Тест: проверка корректного вывода списка транзакций."""
    my_data = [
        {
            "date": "2019-08-26T10:50:58.294041",
            "description": "Перевод организации",
            "operationAmount": {"amount": "31957.58", "currency": {"name": "руб."}},
            "from": "Maestro 1596837868705199",
            "to": "Счет 64686473678894779589",
        }
    ]

    main._final_question(my_data)

    captured = capsys.readouterr()

    assert "Всего банковских операций в выборке: 1" in captured.out
    assert "26.08.2019 Перевод организации" in captured.out
    assert "Maestro 1596 83** **** 5199 -> Счет **9589" in captured.out
    assert "Сумма: 31957.58 руб." in captured.out


def test_final_question_no_from_field(capsys: pytest.CaptureFixture) -> None:
    """Тест: проверка вывода, когда нет поля from (например, открытие вклада)."""
    my_data = [
        {
            "date": "2019-08-26T10:50:58.294041",
            "description": "Перевод организации",
            "operationAmount": {"amount": "31957.58", "currency": {"name": "руб."}},
            "to": "Счет 64686473678894779589",
        }
    ]

    main._final_question(my_data)

    captured = capsys.readouterr()

    assert "Счет **9589" in captured.out
    assert "->" not in captured.out
