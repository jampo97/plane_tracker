from unittest.mock import Mock, patch


def test_coordinate_box(box_my):
    assert box_my.country == "Finland"
    assert box_my.url == "https://nominatim.openstreetmap.org/search"
    assert box_my.params == {
        "country": box_my.country,
        "format": "json",
        "limit": 1,
    }
    assert box_my.headers == {
        "User-Agent": "test-app/1.0",
    }


@patch("requests.get")
def test_coordinate_box_answer(mock_get, box_my):
    # Настраиваем mock для возврата фиктивного ответа
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [
        {"test_key": 0, "boundingbox": "answer"},
        {"test_key": 1, "boundingbox": 1},
        {"test_key": 2, "boundingbox": 2},
    ]
    mock_get.return_value = mock_response

    result = box_my.answer()

    # Проверяем, что функция возвращает ожидаемый результат
    assert result == "answer"
