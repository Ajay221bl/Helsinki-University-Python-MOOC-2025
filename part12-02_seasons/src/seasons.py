# Write your solution here:

def sort_by_seasons(show: list):
    def order_by_seasons(series: dict):
        return series["seasons"]
    
    return sorted(show, key=order_by_seasons)




if __name__ == "__main__":
    show = [{ "name": "Dexter", "rating": 8.6, "seasons" : 9}, {"name" : "Friends", "rating" : 8.7, "seasons": 32} ]

    print("Rating according to IMDB")
    for show in sort_by_seasons(show):
        print(f"{show['name']} {show['seasons']} seasons")
