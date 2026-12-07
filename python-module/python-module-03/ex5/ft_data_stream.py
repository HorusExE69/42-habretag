import random
from typing import Generator

PLAYERS = ["Horus", "Coldified", "Tenz", "Faker", "ItzTimmy", "Guesti",
           "Swight", "Fugu", "Zen", "Pixie", "Benjyfishy", "Wemmbu"]
ACTIONS = ["Win RLCS", "Win FNCS", "Win ALGS", "Win VCT", "Win LCS",
           "Win BSCS", "No Scope", "Ace", "Clutch", "Triple Reset", "Psycho",
           "Kill Framefrags", "Do Elytra Mace + Minecart TNT", "Reach HT1"]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(
        events: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while events:
        event = random.choice(events)
        events.remove(event)
        yield event


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for i in range(1000):
        name, action = next(gen)
        print(f"Event {i}: Player {name} did action {action}")
    events = [next(gen) for _ in range(10)]
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
