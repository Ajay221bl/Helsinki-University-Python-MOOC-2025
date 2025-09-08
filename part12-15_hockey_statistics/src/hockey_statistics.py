# Write your solution here
import json
def loading_json(file_name: str):
    with open(file_name) as my_file:
        data = my_file.read()
    
    players = json.loads(data)
    return players

def display_single_player_stats(name: str, players: list):
    for player in players:
        if player["name"] == name:
            player_team = player["team"]
            player_goals_assists = f"{str(player["goals"]).rjust(3)} + {str(player["assists"]).rjust(2)} = {str(player["goals"] + player["assists"]).rjust(3)}"
            return f"{name.ljust(21)}{player_team.ljust(4)}{player_goals_assists}"

def team_names(players: list):
    team_list = []
    for player in players:
        if player["team"] not in team_list:
            team_list.append(player["team"])
    return team_list
def country_names(players: list):
    country_list = []
    for player in players:
        if player["nationality"] not in country_list:
            country_list.append(player["nationality"])
    return country_list

def players_from_team(team: str, players: list):
    players_stat_list = []
    for player in players:
        if player["team"] == team:
            players_stat_list.append(player)
    
    for player in sorted(players_stat_list, key= lambda player: player["goals"] + player["assists"], reverse=True):
        print(display_single_player_stats(player["name"], players))


def players_from_country(country: str, players: list):
    players_stat_list = []
    for player in players:
        if player["nationality"] == country:
            players_stat_list.append(player)

    for player in sorted(players_stat_list, key = lambda player: player["goals"] + player["assists"], reverse=True):
        print(display_single_player_stats(player["name"], players))

def most_points(how_many_players: int, players: list):
    players_list = []
    for i in range(how_many_players):
        
        players_list.append(sorted(players, key= lambda player: (player["goals"] + player["assists"], player["goals"]), reverse=True)[i])

    for player in players_list:
        print(display_single_player_stats(player["name"], players))

def most_goals(how_many_players: int, players: list):
    players_list = []
    for i in range(how_many_players):
        players_list.append(sorted(players, key= lambda player: (-player["goals"], player["games"]))[i])
    for player in players_list:
        print(display_single_player_stats(player["name"], players))

def commands():
    print("commands:")
    print("0 quit")
    print("1 search for player")
    print("2 teams")
    print("3 countries")
    print("4 players in team")
    print("5 players from country")
    print("6 most points")
    print("7 most goals")

def main():
    file_name = input("file name:")
    players = loading_json(file_name)
    print(f"read the data of {len(players)} players")
    commands()
    while True:
        command = int(input("command: "))
        if command == 0:
            break
        elif command == 1:
            name = input("name: ")
            print(display_single_player_stats(name, players))
        elif command == 2:
            for name in sorted(team_names(players)):
                print(name)
        elif command == 3:
            for name in sorted(country_names(players)):
                print(name)
        elif command == 4:
            team = input("team: ")
            players_from_team(team, players)
        elif command == 5:
            country = input("country: ")
            players_from_country(country, players)
        elif command == 6:
            how_many = int(input("how many: "))
            most_points(how_many, players)
        elif command == 7:
            how_many = int(input("how many: "))
            most_goals(how_many, players)


main()