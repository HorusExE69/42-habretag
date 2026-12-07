from collections.abc import Callable
from typing import Any

Spell = Callable[[str, int], str]


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def shield(target: str, power: int) -> str:
    return f"Shield protects {target} with {power} armor"


def lightning(target: str, power: int) -> str:
    return f"Lightning strikes {target} for {power} damage"


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    if not callable(base_spell):
        raise TypeError("base_spell must be callable")

    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def spell_combiner(spell1: Spell,
                   spell2: Spell) -> Callable[[str, int], tuple[str, str]]:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("both spells must be callable")

    def both(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return both


def conditional_caster(condition: Callable[[str, int], bool],
                       spell: Spell) -> Spell:
    if not callable(condition) or not callable(spell):
        raise TypeError("condition and spell must be callable")

    def spell_if(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return spell_if


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    for s in spells:
        if not callable(s):
            raise TypeError("every spell must be callable")

    def comp_spell(target: str, power: int) -> list[str]:
        return [s(target, power) for s in spells]
    return comp_spell


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    first, second = combined("Dragon", 25)
    print(f"Combined spell result: {first}, {second}")

    print("\nTesting power amplifier...")
    base_power, multiplier = 10, 3
    mega_fireball = power_amplifier(fireball, multiplier)
    print(f"Original: {base_power}, Amplified: {base_power * multiplier}")
    print(f"  {fireball('Goblin', base_power)}")
    print(f"  {mega_fireball('Goblin', base_power)}")

    print("\nTesting conditional caster...")
    strong_only = conditional_caster(lambda t, p: p >= 20, lightning)
    print(f"Power 50: {strong_only('Troll', 50)}")
    print(f"Power 5: {strong_only('Troll', 5)}")

    print("\nTesting spell sequence...")
    combo = spell_sequence([shield, heal, fireball])
    for result in combo("Knight", 15):
        print(f"  {result}")

    print("\nTesting callable() protection...")
    try:
        not_a_spell: Any = "not a spell"
        spell_combiner(fireball, not_a_spell)
    except TypeError as error:
        print(f"Caught TypeError: {error}")


if __name__ == "__main__":
    main()
