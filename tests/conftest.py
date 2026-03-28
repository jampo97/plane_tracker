import pytest

from src.api_work import ApiWork
from src.get_coordinate_box import CoordinateBox
from src.get_plane_info import AllPlane, PlaneInfo


@pytest.fixture()
def my_data() -> list:
    return [
        {"id": 1, "baro_altitude": 10, "plane_country": "Rus"},
        {"id": 2, "baro_altitude": 20, "plane_country": "Rus"},
        {"id": 3, "baro_altitude": 30, "plane_country": "USA"},
        {"id": 4, "baro_altitude": 40, "plane_country": "Rus"},
        {"id": 5, "baro_altitude": 50, "plane_country": "Rus"},
    ]


@pytest.fixture
def api_my():
    return ApiWork("Finland")


@pytest.fixture
def box_my():
    return CoordinateBox("Finland")


@pytest.fixture
def all_plane_my():
    return AllPlane("Finland")


@pytest.fixture
def my_plane_info():
    return PlaneInfo(["0", "1", "2", 3, 4, 5, 6, 7, 8, 9])
