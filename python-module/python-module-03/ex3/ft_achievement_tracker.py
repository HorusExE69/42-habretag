import random

ACHIEVEMENTS = [
    "Greatest Swordman In The World",
    "Surgeon Of Death",
    "King Of Hell",
    "Mr. Prince",
    "Heavenly Demon",
    "Soul King",
    "Devil Child",
    "First Son Of The Sea",
    "Flame Emperor",
    "Dark King",
    "King Of Beasts",
    "Humanity's Strongest Soldier",
    "The Hope Of Humanity",
    "The Honored One",
    "The Symbol Of Peace",
    "The Hero Killer",
    "Dragon's Sin of Wrath",
    "Lion's Sin of Pride",
    "Fox's Sin of Greed",
    "Serpent's Sin of Envy",
    "Boar's Sin of Gluttony",
    "Goat's Sin of Lust",
    "Grizzly's Sin of Sloth",
]


def gen_player_achievements(achievements: list[str]) -> set[str]:
    nb = random.randint(len(achievements) // 3, 2 * len(achievements) // 3)
    return set(random.sample(achievements, nb))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    players = {
        name: gen_player_achievements(ACHIEVEMENTS)
        for name in ["Horus", "Ra", "Anubis", "Isis"]
    }
    every: set[str] = set()
    common = set(ACHIEVEMENTS)
    for name in players:
        print(f"Player {name}: {players[name]}")
        every = every.union(players[name])
        common = common.intersection(players[name])
    print(f"\nAll distinct achievements: {every}")
    print(f"\nCommon achievements: {common}\n")
    for name in players:
        only = set(players[name])
        for other in players:
            if other != name:
                only = only.difference(players[other])
        print(f"Only {name} has: {only}")
    print("")
    for name in players:
        missing = set(ACHIEVEMENTS).difference(players[name])
        print(f"{name} is missing: {missing}")
