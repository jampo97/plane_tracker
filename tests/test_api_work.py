from unittest.mock import Mock, patch


def test_api_work_country(api_my):
    assert api_my.country == "Finland"
    assert api_my.url is None
    assert api_my.params is None
    assert api_my.headers is None


def test_api_work_err_response(api_my, capsys):
    api_my.response()
    captured = capsys.readouterr()
    assert captured.out == "url - None, params - None, headers - None\n"


@patch("requests.get")
def test_api_work(mock_get, api_my):
    # Настраиваем mock для возврата фиктивного ответа
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = ["some info"]
    mock_get.return_value = mock_response

    result = api_my.answer()

    # Проверяем, что функция возвращает ожидаемый результат
    assert result == ["some info"]

    # Проверяем, что requests.get был вызван с правильными аргументами
    mock_get.assert_called_once_with(url=None, params=None, headers=None)


@patch("requests.get")
def test_api_work_no_connect(mock_get, api_my, capsys):
    # Настраиваем mock для возврата фиктивного ответа
    mock_response = Mock()
    mock_response.status_code = 400
    mock_get.return_value = mock_response

    api_my.response()

    captured = capsys.readouterr()
    assert captured.out == "Запрос не был успешным.\n"
