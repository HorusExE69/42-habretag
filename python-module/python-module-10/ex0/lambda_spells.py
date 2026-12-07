from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: list[dict[str, Any]],
                 min_power: int) -> list[dict[str, Any]]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    strongest = max(mages, key=lambda m: m["power"])["power"]
    weakest = min(mages, key=lambda m: m["power"])["power"]
    powers = list(map(lambda m: m["power"], mages))
    avg = round(sum(powers) / len(powers), 2)
    return {"max_power": strongest, "min_power": weakest, "avg_power": avg}


def main() -> None:
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Shadow Cloak", "power": 64, "type": "armor"},
        {"name": "Storm Ring", "power": 77, "type": "ring"},
    ]
    mages = [
        {"name": "Alex", "power": 88, "element": "fire"},
        {"name": "Jordan", "power": 45, "element": "water"},
        {"name": "Riley", "power": 72, "element": "earth"},
        {"name": "Casey", "power": 31, "element": "air"},
    ]
    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    ranked = artifact_sorter(artifacts)
    first, second = ranked[0], ranked[1]
    print(f"{first['name']} ({first['power']} power) comes before "
          f"{second['name']} ({second['power']} power)")

    print("Testing power filter...")
    strong = power_filter(mages, 50)
    print(f"Mages with power >= 50: "
          f"{', '.join(map(lambda m: m['name'], strong))}")

    print("Testing spell transformer...")
    print(" ".join(spell_transformer(spells)))

    print("Testing mage stats...")
    print(mage_stats(mages))
    print(f"Empty list: {mage_stats([])}")


if __name__ == "__main__":
    main()
