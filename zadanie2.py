import random

class WordBank:
    def __init__(self):
        self.words = ["python", "programowanie", "wisielec", "komputer","gra","święta"]

    def get_random_word(self):
        return random.choice(self.words)


class Player:
    def __init__(self, name):
        self.name = name
        self.errors = 0


class Game:
    MAX_ERRORS = 5   

    def __init__(self, player, word):
        self.player = player
        self.word = word
        self.guessed_letters = set()
        self.hidden_word = ["_" for _ in word]

    def guess_letter(self, letter):
        if letter in self.word:
            for i, char in enumerate(self.word):
                if char == letter:
                    self.hidden_word[i] = letter
        else:
            self.player.errors += 1

        self.guessed_letters.add(letter)

    def is_won(self):
        return "_" not in self.hidden_word

    def is_lost(self):
        return self.player.errors >= self.MAX_ERRORS

    def show_state(self):
        print("Słowo:", " ".join(self.hidden_word))
        print(f"Błędy: {self.player.errors}/{self.MAX_ERRORS}")
        print("Użyte litery:", ", ".join(self.guessed_letters))



bank = WordBank()
player = Player("Gracz")
word = bank.get_random_word()
game = Game(player, word)

while not game.is_won() and not game.is_lost():
    game.show_state()
    letter = input("Podaj literę: ").lower()
    game.guess_letter(letter)

if game.is_won():
    print("Wygrałeś! Słowo to:", word)
else:
    print("Przegrałeś! Słowo to:", word)
