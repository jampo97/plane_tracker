from src.get_coordinate_box import CoordinateBox
from src.get_plane_info import AllPlane
from src.plane_info_to_file import ToJsonFile
from src.user_functions import filter_by_country, top_plane_by_altitude

if __name__ == "__main__":

    country_box = input("Введите название страны")
    box = CoordinateBox(country_box)
    print(box.answer())

    api_info = AllPlane(country_box)
    api_info_all_plane = api_info.answer()

    for plane in api_info_all_plane:
        p = ToJsonFile(plane)
        p.add_plane()

    plane1 = ToJsonFile(["10", "1", "2", 3, 4, 5, 6, 10000, 8, 965])
    plane1.add_plane()

    all_plane_dict = plane1.get_info()
    print(all_plane_dict)

    my_top = top_plane_by_altitude(all_plane_dict)
    print(my_top)

    my_filter = filter_by_country(all_plane_dict)
    print(my_filter)
