import random


if __name__ == "__main__":
    print("=== Game data analyst ===")
    players = [
        "Alice", "bob", "Charlie", "dylan",
        "Emma", "Gregory", "john", "kevin", "Liam"]
    print("=== Game Data Alchemist ===")
    print()
    print(f"Initial list of players: {players}")
    capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized}")
    cap_only = [name for name in players if name[0].isupper()]
    print(f"New list of capitalized names only: {cap_only}")
    score = {name: random.randint(1, 1000) for name in capitalized}
    print(f"Score dict: {score}")
    score_tot = sum(score.values())
    avg = round((score_tot / 9), 2)
    print(f"Score average: {avg}")
    abv_avg = {name: s for name, s in score.items() if s > avg}
    print(f"High score: {abv_avg}")
