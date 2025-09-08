# Write your solution here
import math
def get_station_data(filename: str):
    with open(filename) as new_file:
        cities_coordinates = {}
        for row in new_file:
            parts = row.split(";")

            if parts[0] == "Longitude":
                continue
            cities_coordinates[parts[3].strip()] = (float(parts[0].strip()), float(parts[1].strip()))
    print(cities_coordinates)
    return cities_coordinates

def distance(stations: dict, station1: str, station2: str):
    if station1 in stations and station2 in stations:
        station1_long = stations[station1][0]
        station1_lat = stations[station1][1]

        station2_long = stations[station2][0]
        station2_lat = stations[station2][1]
        x_km = (station1_long - station2_long) * 55.26
        y_km = (station1_lat - station2_lat) * 111.2
        distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km


def greatest_distance(stations):
    stations_list = []
    for station in stations.keys():
        stations_list.append(station)
    greatest_distance = 0
    for i in range(len(stations_list)-1):
        for j in range(i+1,len(stations_list)):
            current_distance = distance(stations, stations_list[i], stations_list[j])
            if current_distance > greatest_distance:
                greatest_distance = current_distance
                i_value = i
                j_value = j
    return (stations_list[i_value], stations_list[j_value], greatest_distance)


if __name__ == "__main__":
    stations = get_station_data("stations2.csv")
    d = distance(stations, "Designmuseo", "Hietalahdentori")
    print(d)
    d = distance(stations, "Viiskulma", "Kaivopuisto")
    print(d)
    station1, station2, greatest = greatest_distance(stations)
    print(station1, station2, greatest)

