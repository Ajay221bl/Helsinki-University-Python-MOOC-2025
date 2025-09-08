import random

class WordGame():
    def __init__(self, rounds: int):
        self.wins1 = 0
        self.wins2 = 0
        self.rounds = rounds

    def round_winner(self, player1_word: str, player2_word: str):
        return random.randint(1, 2)

    def play(self):
        print("Word game:")
        for i in range(1, self.rounds + 1):
            print(f"round {i}")
            answer1 = input("player1: ")
            answer2 = input("player2: ")

            winner = self.round_winner(answer1, answer2)
            if winner == 1:
                self.wins1 += 1
                print("player 1 won")
            elif winner == 2:
                self.wins2 += 1
                print("player 2 won")
            else:
                print("It's a tie!")

        print("game over, wins:")
        print(f"player 1: {self.wins1}")
        print(f"player 2: {self.wins2}")


class LongestWord(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)

    def round_winner(self, player1_word: str, player2_word: str):
        if len(player1_word) > len(player2_word):
            return 1
        elif len(player1_word) < len(player2_word):
            return 2
        else:
            return 0

class MostVowels(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)
    
    def round_winner(self, player1_word: str, player2_word: str):
        vowels = "aeiouAEIOU"
        num_of_vowels1 = 0
        num_of_vowels2 = 0
        for char in player1_word:
            if char in vowels:
                num_of_vowels1 += 1
        for char in player2_word:
            if char in vowels:
                num_of_vowels2 += 1
        if num_of_vowels1 > num_of_vowels2:
            return 1
        elif num_of_vowels1 < num_of_vowels2:
            return 2
        else:
            return 0
    
class RockPaperScissors(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)
    
    def round_winner(self, player1_word: str, player2_word: str):
        player1_choice = player1_word.lower()
        player2_choice = player2_word.lower()

        valid_moves = {"rock", "paper", "scissors"}

        is_p1_valid = player1_choice in valid_moves
        is_p2_valid = player2_choice in valid_moves

        rules = {
            "rock": "scissors",
            "paper": "rock",
            "scissors": "paper"
        }

        if not is_p1_valid and not is_p2_valid:
            return 0
        elif not is_p1_valid:
            return 2
        elif not is_p2_valid:
            return 1
        
        if player1_choice == player2_choice:
            return 0
        elif rules.get(player1_choice) == player2_choice:
            return 1
        elif rules.get(player2_choice) == player1_choice:
            return 2
        return 0


if __name__ == "__main__":
    p_vowels = MostVowels(3)
    p_vowels.play()

    p_rps = RockPaperScissors(3)
    p_rps.play()