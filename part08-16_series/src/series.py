# Write your solution here:
class Series:
    def __init__(self, title: str, num_of_seasons: int, genres: list):
        self.title = title
        self.num_of_seasons = num_of_seasons
        self.genres = genres
        self.rating = 0
        self.rating_total = 0
        self.rating_count = 0

    def __str__(self):
        if self.rating_count == 0:
            return f"{self.title} ({self.num_of_seasons} seasons)\ngenres: {", ".join(self.genres)}\nno ratings"
        elif self.rating_count >0:
            return f"{self.title} ({self.num_of_seasons} seasons)\ngenres: {", ".join(self.genres)}\n{self.rating_count} ratings, average {self.rating_total / self.rating_count:.1f} points"
    def rate(self, rating: str):
        if rating >= 0 and rating <= 5:
            self.rating = rating
            self.rating_total += rating
            self.rating_count += 1


def minimum_grade(grade: float, series_list: list):
    filtered_list = []
    for series in series_list:
        if series.rating >=grade:
            filtered_list.append(series)
    return filtered_list


def includes_genre(genre: str, series_list: list):
    filtered_list = []
    for series in series_list:
        if genre in series.genres:
            filtered_list.append(series)
    return filtered_list


if __name__ == "__main__":
    s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    s1.rate(5)
    s2 = Series("South Park", 24, ["Animation", "Comedy"])
    s2.rate(3)
    s3 = Series("Friends", 10, ["Romance", "Comedy"])
    s3.rate = 3

    series_list = [s1, s2, s3]

    print("a minimum grade of 4.5: ")
    for series in minimum_grade(4.5, series_list):
        print(series.title)

    print("genre Comedy:")
    for series in includes_genre("Comedy", series_list):
        print(series.title)

