import random
from typing import Generator

PLAYERS = ["alice", "bob", "charlie", "dylan"]
ACTIONS = [
    "run", "eat", "sleep", "grab", "move",
    "climb", "swim", "release", "use",
]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(
    events: list[tuple[str, str]],
) -> Generator[tuple[str, str], None, None]:
    while events:
        choice = random.choice(events)
        events.remove(choice)
        yield choice


def main() -> None:
    print("Game Data Stream Processor")
    g = gen_event()

    for i in range(1000):
        name, action = next(g)
        print(f"Event {i}: Player {name} did action {action}")

    events = [next(g) for _ in range(10)]
    print(f"Built list of 10 events: {events}")

    for ev in consume_event(events):
        print(f"Got event from list: {ev}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
