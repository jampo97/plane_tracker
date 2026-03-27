from unittest.mock import patch

import pytest

from src.api_work import ApiWork
from src.get_coordinate_box import CoordinateBox
from src.get_plane_info import AllPlane, PlaneInfo


@patch.object(CoordinateBox, "answer", return_value=[1, 2, 3, 4])
def test_all_plane_init(mock_answer):
    all_plane_my = AllPlane("Finland")
    assert all_plane_my.country == "Finland"
    assert all_plane_my.url == "https://opensky-network.org/api/states/all?"
    assert all_plane_my.coordinate == [1, 2, 3, 4]
    assert all_plane_my.params == {"lamin": 1, "lamax": 2, "lomin": 3, "lomax": 4}


@patch("src.get_plane_info.PlaneInfo")  # Заменяем PlaneInfo на мок-объект
@patch.object(ApiWork, "answer", return_value={"states": "result"})
def test_all_plane_answer(mock_api, mock_plane_info, all_plane_my):
    assert all_plane_my.answer() == "result"
    mock_plane_info.assert_called()  # Проверяем, был ли вызван PlaneInfo


def test_plane_info_init_err(my_plane_info, capsys):
    with pytest.raises(TypeError) as no_date:
        PlaneInfo(1)
    assert str(no_date.value) == "Информация о самолете пришла в неверном формате"


def test_plane_info_str(my_plane_info, capsys):
    print(my_plane_info)
    captured = capsys.readouterr()
    assert captured.out == "0, 2, 9, 7\n"


def test_eq_planes_err(my_plane_info):
    test_plane = "no_class_PlaneInfo"
    with pytest.raises(TypeError) as no_date:
        test_plane == my_plane_info
    assert str(no_date.value) == "Информация о самолете пришла в неверном формате"


def test_eq_planes(my_plane_info):
    test_plane = PlaneInfo(["test0", "test1", "test2", 30, 40, 50, 60, 7, 80, 9])
    result = test_plane == my_plane_info
    assert result is True


def test_eq_planes_false(my_plane_info):
    test_plane = PlaneInfo(["test0", "test1", "test2", 30, 40, 50, 60, 70, 80, 90])
    result = test_plane == my_plane_info
    assert result is False


def test_valid_str():
    assert PlaneInfo.is_string("text") == "text"


def test_valid_str_err():
    assert PlaneInfo.is_string(["result"]) is None


def test_valid_float():
    assert PlaneInfo.is_float(1000) == 1000.0


def test_valid_float_err():
    assert PlaneInfo.is_float(["result"]) == 1
