from unittest.mock import patch

import pytest

from src.user_functions import filter_by_country, top_plane_by_altitude


@patch("builtins.input", return_value="2")
def test_top_plane_by_altitude(mock_input, my_data):
    assert top_plane_by_altitude(my_data) == [
        {"id": 5, "baro_altitude": 50, "plane_country": "Rus"},
        {"id": 4, "baro_altitude": 40, "plane_country": "Rus"},
    ]


@patch("builtins.input", return_value="1")
def test_top_plane_by_altitude_empty_data(mock_input):
    with pytest.raises(ValueError) as no_date:
        top_plane_by_altitude([])
    assert str(no_date.value) == "Нет данных для создания списка"


# при вводе неверного значения топа, возвращается список
@patch("builtins.input", return_value="6")
def test_top_plane_by_altitude_err_top(mock_input, my_data):
    with pytest.raises(ValueError) as no_date:
        top_plane_by_altitude(my_data)
    assert str(no_date.value) == "Неверно введено число для поиска (больше списка)"


# при вводе неверного значения топа, возвращается список
@patch("builtins.input", return_value="word")
def test_top_plane_by_altitude_err_top2(mock_input, my_data):
    with pytest.raises(ValueError) as no_date:
        top_plane_by_altitude(my_data)
    assert str(no_date.value) == "Неверно введено число для поиска (не число)"


@patch("builtins.input", return_value="1")
def test_top_plane_by_altitude_err_data(mock_input):
    with pytest.raises(ValueError) as no_date:
        top_plane_by_altitude(999)
    assert str(no_date.value) == "Нет данных для создания списка"


@patch("builtins.input", return_value="USA")
def test_filter_by_country(mock_input, my_data):
    assert filter_by_country(my_data) == [{"baro_altitude": 30, "id": 3, "plane_country": "USA"}]


@patch("builtins.input", return_value="country")
def test_filter_by_country_no_match(mock_input, capsys, my_data):
    filter_by_country(my_data)
    captured = capsys.readouterr()
    assert captured.out == "По данному поиску - country - не найдено ни одного совпадения\n"
