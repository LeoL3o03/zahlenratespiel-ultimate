# main.py

import random
import time

class Player:
    def __init__(self, username):
        self.username = username
        self.streak = 0
        self.achievements = []
        self.xp = 0
        self.level = 1

    def add_xp(self, amount):
        self.xp += amount
        if self.xp >= self.level * 100:  # Simple leveling system
            self.level += 1
            self.xp = 0
            print(f"{self.username} leveled up to Level {self.level}!")

class Game:
    def __init__(self):
        self.players = {}
        self.highscores = []

    def add_player(self, username):
        self.players[username] = Player(username)

    def start_game(self, username):
        player = self.players[username]
        number_to_guess = random.randint(1, 100)
        attempts = 0
        start_time = time.time()
        
        while True:
            guess = int(input(f"{username}, guess a number (1-100): "))
            attempts += 1
            
            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations {username}! You've guessed the number in {attempts} attempts.")
                player.add_xp(10)  # Setting xp reward
                self.update_highscore(username, attempts, time.time() - start_time)
                break


    def update_highscore(self, username, attempts, time_taken):
        self.highscores.append((username, attempts, time_taken))
        self.highscores.sort(key=lambda x: x[1])  # Sort by attempts
        print("Highscores Updated!")

    def display_highscores(self):
        print("Highscores:")
        for score in self.highscores:
            print(f"User: {score[0]}, Attempts: {score[1]}, Time: {score[2]:.2f} seconds")

if __name__ == "__main__":
    game = Game()

    # Main loop to add players and start the game
    while True:
        action = input("Enter 'add' to add a player, 'start' to start game, 'highscores' to view highscores, or 'exit': ")
        if action == 'add':
            username = input("Enter username: ")
            game.add_player(username)
        elif action == 'start':
            username = input("Enter your username to start: ")
            if username in game.players:
                game.start_game(username)
            else:
                print("Player not found.")
        elif action == 'highscores':
            game.display_highscores()
        elif action == 'exit':
            break
        else:
            print("Invalid action. Please try again.")
