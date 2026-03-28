from src.api_work import ApiWork
from src.get_coordinate_box import CoordinateBox


class AllPlane(ApiWork):
    """Сбор данных из АПИ о самолетах"""

    def __init__(self, country):
        super().__init__(country)
        self.coordinate = CoordinateBox(country).answer()
        self.url = "https://opensky-network.org/api/states/all?"
        self.params = {
            "lamin": self.coordinate[0],
            "lamax": self.coordinate[1],
            "lomin": self.coordinate[2],
            "lomax": self.coordinate[3],
        }

    def response(self):
        """Получаем результат запроса"""
        return super().response()

    def answer(self):
        """Забираем нужные данные ()"""

        answer = super().answer()
        for a in answer["states"]:
            PlaneInfo(a)
            # new_file.add_plane(a)
        return answer["states"]


class PlaneInfo:
    """Валидация данных самолета"""

    __slots__ = ("identifier", "callsign", "plane_country", "velocity", "baro_altitude")

    def __init__(self, my_list):
        if not isinstance(my_list, list):
            raise TypeError("Информация о самолете пришла в неверном формате")
        self.identifier = self.is_string(my_list[0])  # уникальный идентификатор борта
        self.callsign = self.is_string(my_list[1])  # позывной рейса
        self.plane_country = self.is_string(my_list[2])  # Страна регистрации ВС
        self.velocity = self.is_float(my_list[9])  # горизонтальная скорость (м/с)
        self.baro_altitude = self.is_float(my_list[7])  # барометрическая высота (м)

    @staticmethod
    def is_string(text):
        """Валидация текстового значения"""

        if isinstance(text, str):
            return text
        else:
            print(f"Неуспешная валидация {text}")

    @staticmethod
    def is_float(num):
        """Валидация цифрового значения"""

        if isinstance(num, (float, int)):
            return num
        else:
            num = 1
            print(f"Неуспешная валидация {num}")
            return num

    def __eq__(self, other):
        """Проверяем условие равенства высоты и скорости у 2 самолетов"""
        if not isinstance(other, PlaneInfo):
            raise TypeError("Информация о самолете пришла в неверном формате")
        return self.velocity == other.velocity and self.baro_altitude == other.baro_altitude

    def __str__(self):
        return f"{self.identifier}, {self.plane_country}, {self.velocity}, {self.baro_altitude}"


if __name__ == "__main__":
    info = AllPlane("Finland")
    plane1 = PlaneInfo(["10", "1", "2", 3, 4, 5, 6, 10000, 8, 965])
    plane2 = PlaneInfo(["10", "11", "21", 31, 41, 51, 61, 10000, 81, 965])
    print(plane1 == plane2)
    print(info.answer()[0])
