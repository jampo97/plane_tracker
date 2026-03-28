from src.api_work import ApiWork


class CoordinateBox(ApiWork):
    """Нахождение крайних точек прямоугольника, описывающего страну"""

    def __init__(self, country):
        super().__init__(country)
        self.url = "https://nominatim.openstreetmap.org/search"
        self.params = {
            "country": self.country,
            "format": "json",
            "limit": 1,
        }
        self.headers = {
            "User-Agent": "test-app/1.0",
        }

    def response(self):
        """Получаем результат запроса"""
        return super().response()

    def answer(self):
        """Забираем нужные данные (коробка из 4 координат)"""
        answer = super().answer()
        return answer[0]["boundingbox"]
