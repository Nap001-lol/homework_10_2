from src import services


def test_process_bank_search_success() -> None:
    """Тест: успешное выполнение функции"""
    result = services.process_bank_search(
        [
            {"description": "Перевод организации"},
            {"description": "перевод организации"},
            {"description": "Покупка организации"},
        ],
        "Перевод",
    )
    assert result == [{"description": "Перевод организации"}, {"description": "перевод организации"}]
    assert len(result) == 2
    assert result[0]["description"] == "Перевод организации"


def test_process_bank_search_empty_result() -> None:
    """Тест: отсутствие искомого слова в списке"""
    result = services.process_bank_search([{"description": "Перевод организации"}], "нет слова")

    assert result == []
    assert len(result) == 0


def test_process_bank_search_empty_string() -> None:
    """Тест: отсутствие искомого слова"""
    result = services.process_bank_search([{"description": "Перевод организации"}], "")

    assert result == []
    assert len(result) == 0


def test_process_bank_operations_success() -> None:
    """Тест: успешное выполнение функции"""
    my_data = [
        {
            "description": "Перевод организации",
        },
        {"description": "Перевод организации"},
        {"description": "Перевод со счета на счет"},
        {"description": "Перевод со счета на счет"},
        {"description": "Перевод с карты на карту"},
    ]
    my_list = ["Перевод организации", "Перевод со счета на счет", "Перевод с карты на карту"]
    result = services.process_bank_operations(my_data, my_list)
    assert result == {"Перевод организации": 2, "Перевод со счета на счет": 2, "Перевод с карты на карту": 1}
