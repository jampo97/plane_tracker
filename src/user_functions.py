def top_plane_by_altitude(data):
    """Список самолетов самых высоких"""

    top = input("Количество самолетов в списке")

    if not isinstance(data, list) or not data:
        raise ValueError("Нет данных для создания списка")

    if not top.isdigit():
        raise ValueError("Неверно введено число для поиска (не число)")
    else:
        top = int(top)

    if not (top <= len(data)):
        raise ValueError("Неверно введено число для поиска (больше списка)")

    sorted_data = sorted(data, key=lambda x: x["baro_altitude"], reverse=True)[:top]
    return sorted_data


def filter_by_country(data):
    """Фильтр по стране регистрации ВС"""
    country = input("Страна регистрации ВС")

    filtered_data = [plane for plane in data if plane["plane_country"] == country]

    if not filtered_data:
        print(f"По данному поиску - {country} - не найдено ни одного совпадения")

    return filtered_data
