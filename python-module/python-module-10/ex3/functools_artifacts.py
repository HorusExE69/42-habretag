import operator
from collections.abc import Callable
from functools import lru_cache, partial, reduce, singledispatch
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    operations: dict[str, Callable[[int, int], int]] = {
        "add": operator.add, "multiply": operator.mul,
        "max": max, "min": min
    }
    if not spells:
        return 0
    if operation not in operations.keys():
        raise ValueError(f"Invalid operation '{operation}'")
    return reduce(operations[operation], spells)


def enchant(power: int, element: str, target: str) -> str:
    return f"{element} enchantment ({power}) on {target}"


def partial_enchanter(base_enchantment: Callable[[int, str, str], str]
                      ) -> dict[str, Callable[[str], str]]:
    return {
        "fire": partial(base_enchantment, 50, "Fire"),
        "wind": partial(base_enchantment, 50, "Wind"),
        "ice": partial(base_enchantment, 50, "Ice")
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        return 0
    if n == 0 or n == 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    @cast.register
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast.register
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast.register(list)
    def _(spell: list[Any]) -> str:
        if not spell:
            return "Multi-cast failed: no spell to cast"
        if len(spell) == 1:
            return f"Single cast: {cast(spell[0])}"
        return f"Multi-cast: {len(spell)} spells"

    return cast


def main() -> None:
    print("Testing spell reducer...")
    powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")
    print(f"Min: {spell_reducer(powers, 'min')}")
    print(f"Empty list: {spell_reducer([], 'add')}")
    try:
        spell_reducer(powers, "divide")
    except ValueError as error:
        print(f"Error: {error}")

    print("Testing partial enchanter...")
    enchants = partial_enchanter(enchant)
    for element in enchants:
        print(enchants[element]("Sword"))

    print("Testing memoized fibonacci...")
    for n in [0, 1, 10, 15]:
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(f"Cache: {memoized_fibonacci.cache_info()}")

    print("Testing spell dispatcher...")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("fireball"))
    print(cast(["fireball", "heal", "shield"]))
    print(cast(3.14))
    print(cast(["heal"]))
    print(cast([]))


if __name__ == "__main__":
    main()
