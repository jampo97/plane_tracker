from abc import ABC, abstractmethod

import requests


class AbstractApi(ABC):
    """Абстрактный класс обработки АПИ"""

    @abstractmethod
    def response(self):
        pass

    @abstractmethod
    def answer(self):
        pass


class ApiWork(AbstractApi):
    """Обработка апи запроса"""

    def __init__(self, country):
        self.country = country
        self.url = None
        self.params = None
        self.headers = None

    def response(self):
        """Получаем результат запроса"""

        try:
            response = requests.get(url=self.url, params=self.params, headers=self.headers)
        except Exception:
            print(f"url - {self.url}, params - {self.params}, headers - {self.headers}")
            return False
        if response.status_code == 200:
            return response
        else:
            print("Запрос не был успешным.")
            return False

    def answer(self):
        """Забираем нужные данные ()"""
        data = self.response()
        answer = data.json()
        return answer
