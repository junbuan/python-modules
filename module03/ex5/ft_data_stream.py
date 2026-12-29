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


def consume_event(events: list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        idx = random.randrange(len(events))
        picked = events.pop(idx)
        yield picked


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")
    saved_event: list[tuple[str, str]] = []
    for i in range(10):
        saved_event += [next(stream)]
    print(f"Built list of 10 events: {saved_event}")
    for event in consume_event(saved_event):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {saved_event}")
