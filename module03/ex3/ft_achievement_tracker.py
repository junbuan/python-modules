import random

ACHIEVEMENTS = [
    "First Steps", "Speed Runner", "Survivor", "Strategist",
    "Master Explorer", "Treasure Hunter", "Collector Supreme",
    "Untouchable", "Boss Slayer", "Sharp Mind",
    "Crafting Genius", "World Savior", "Unstoppable",
    "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    count = random.randint(6, 9)
    return set(random.sample(ACHIEVEMENTS, count))


if __name__ == "__main__":
    print("=== Achievements tracking system ===")
    print()
    Alice = gen_player_achievements()
    Bob = gen_player_achievements()
    Charlie = gen_player_achievements()
    Dylan = gen_player_achievements()
    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}")
    print(f"All distinct achievments {Alice.union(Bob, Charlie, Dylan)}")
    print(f"Common achievements {Alice.intersection(Bob, Charlie, Dylan)}")
    print()
    everything = set(ACHIEVEMENTS)
    print(f"Only Alice has: {Alice.difference(Bob, Charlie, Dylan)}")
    print(f"Only Bob has: {Bob.difference(Alice, Charlie, Dylan)}")
    print(f"Only Charlie has: {Charlie.difference(Bob, Alice, Dylan)}")
    print(f"Only Bob has: {Dylan.difference(Bob, Charlie, Alice)}")
    print()
    print(f"Alice is missing: {everything.difference(Alice)}")
    print(f"Bob is missing: {everything.difference(Bob)}")
    print(f"Charlie is missing: {everything.difference(Charlie)}")
    print(f"Dylan is missing: {everything.difference(Dylan)}")
