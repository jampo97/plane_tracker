import json
from abc import ABC, abstractmethod

from src.get_plane_info import PlaneInfo


class AbstractFile(ABC):
    """Абстрактный класс обработки файла"""

    @abstractmethod
    def add_plane(self):
        pass

    @abstractmethod
    def search_plane(self, search_word):
        pass

    @abstractmethod
    def del_plane(self):
        pass


class ToJsonFile(AbstractFile, PlaneInfo, ABC):
    """Обработка JSON файла"""

    def __init__(self, my_list):
        super().__init__(my_list)
        self.__file_name = "output"
        self.plane_info = {
            "identifier": self.identifier,
            "callsign": self.callsign,
            "plane_country": self.plane_country,
            "velocity": self.velocity,
            "baro_altitude": self.baro_altitude,
        }

    def change_file_name(self, new_file_name):
        """Изменить имя файла"""
        self.__file_name = f"{new_file_name}"

    def add_plane(self):
        """Отправляем информацию о самолете в json файл"""

        data = self.get_info()

        if not isinstance(data, list):
            data = []  # Убедимся, что data является списком
        if self.plane_info not in data:  # Проверяем уникальность данных
            data.append(self.plane_info)  # Добавляем информацию о самолете
        self.write_data(data)

    def __len__(self):
        """Подсчет количества самолетов в списке"""
        return len(self)

    def write_data(self, data):
        """Запись данных в JSON файл"""
        with open(f"{self.__file_name}.json", "w") as file:
            json.dump(data, file, indent=1)

    def get_info(self):
        """Получение информации о самолете из json файла"""
        try:
            with open(f"{self.__file_name}.json", "r") as file:
                try:
                    data = json.load(file)
                except json.JSONDecodeError:
                    data = []  # Если файл пустой или содержит некорректный JSON, инициализируем пустой список
        except FileNotFoundError:
            data = []  # Если файла нет, инициализируем пустой список
        return data

    def search_plane(self, search_word):
        """Проверка на наличие ключевого слова"""
        if search_word in self.plane_info:
            return self.plane_info
        else:
            print("Совпадения не найдено")

    def del_plane(self):
        """Удаление информации о самолете"""
        try:
            with open(f"{self.__file_name}.json", "r") as file:
                data = json.load(file)
        except FileNotFoundError, json.JSONDecodeError:
            print("Ошибка: файл не найден или некорректный JSON")
            return

        if self.plane_info in data:
            data.remove(self.plane_info)
        else:
            print("Информация о самолете не найдена в данных")
            return

        self.write_data(data)

        print("Информация о самолете удалена")
