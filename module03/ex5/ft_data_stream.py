import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    names = ["alice",
             "bob",
             "charlie",
             "james",
             "david",
             "mary",
             "daniel",
             "john"]
    actions = [
        "killed monster",
        "found treasure",
        "leveled up",
        "died",
        "used the toilet",
        "is hosting a party",
        "crashed",
        "has been banned",
        "tamed a chicken",
        "just received a Golden Frying Pan!",
        "crafted a M109 howitzer",
        "uninstalled",
        "started a podcast",
        "hates daniel"
    ]
    while True:
        player = random.choice(names)
        action = random.choice(actions)
        yield (player, action)


def consume_event(events: list[tuple[str, str]]) -> Generator[tuple[str, str], None, None]:
    
if __name__ == "__main__":
    a = gen_event()
    for i in range(1000):
        player, action = a
