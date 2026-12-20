"""LogicVault - Version 1: menu, Player class, timer and CSV leaderboard."""
import csv
import os
import time
from datetime import datetime

import rooms

LEADERBOARD_FILE = "leaderboard.csv"


class Player:
    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.time_taken = 0
        self.escape_time = 0

    def add_penalty(self, seconds):
        self.penalties += seconds

    def finish(self, seconds_used):
        self.time_taken = int(round(seconds_used))
        self.escape_time = self.time_taken + self.penalties


def load_scores():
    scores = []
    try:
        with open(LEADERBOARD_FILE, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                try:
                    scores.append((row["name"], int(row["escape_time"]), row["date"]))
                except (KeyError, ValueError):
                    continue
    except FileNotFoundError:
        pass
    except OSError:
        print("Could not read the leaderboard file.")
    return scores


def save_score(player):
    try:
        new_file = not os.path.exists(LEADERBOARD_FILE)
        with open(LEADERBOARD_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["name", "escape_time", "date"])
            writer.writerow([player.name, player.escape_time, datetime.now().strftime("%d-%m-%Y")])
    except OSError:
        print("Could not save your score.")


def show_leaderboard():
    scores = sorted(load_scores(), key=lambda item: item[1])[:5]
    print("\n===== LEADERBOARD (Top 5) =====")
    if not scores:
        print("No scores yet. Be the first to escape!")
        return
    print(f"{'Rank':<6}{'Name':<14}{'Time':<9}Date")
    for rank, (name, seconds, day) in enumerate(scores, start=1):
        print(f"{rank:<6}{name:<14}{str(seconds) + ' s':<9}{day}")


def ask_name():
    while True:
        name = input("Enter your name: ").strip()
        if name.lower() == "quit":
            return None
        if name:
            return name
        print("Name cannot be empty.")


def play_game():
    name = ask_name()
    if name is None:
        print("Game cancelled. No score saved.")
        return
    player = Player(name)
    print(f"Welcome, {name}! Type 'quit' at any answer to leave. Each wrong answer costs 10 seconds.")
    start = time.time()

    escaped = (rooms.room_prime(player) and rooms.room_fibonacci(player)
               and rooms.room_triangle(player) and rooms.room_secret_file(player))

    if escaped:
        player.finish(time.time() - start)
        print("You escaped!")
        print(f"Time: {player.time_taken} s Penalty: {player.penalties} s Escape time: {player.escape_time} s")
        save_score(player)
    else:
        print("You left the vault. No score saved.")


def main():
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
