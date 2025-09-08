# Write your solution here
def who_won(game_board: list):
    player_1_pieces = 0
    player_2_pieces = 0
    for row in game_board:
        for square in row:
            if square == 1:
                player_1_pieces +=1
            elif square == 2:
                player_2_pieces +=1
    if player_1_pieces > player_2_pieces:
        return 1
    elif player_1_pieces < player_2_pieces:
        return 2
    elif player_1_pieces == player_2_pieces:
        return 0
    