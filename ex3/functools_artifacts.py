#! /usr/bin/env python3

from functools import lru_cache, partial, reduce, singledispatch
from operator import add, mul
from typing import Any, Callable


def spell_reducer(spells: list[int], operation: str) -> int:
    funcs = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min,
    }
    return reduce(funcs[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "fire_enchant": partial(base_enchantment, power=50, element="fire"),
        "ice_enchant": partial(base_enchantment, power=50, element="ice"),
        "lightning_enchant": partial(
            base_enchantment, power=50, element="lightning"
        ),
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:

    @singledispatch
    def enchant(val: Any) -> None:
        raise NotImplementedError(f"Invalid spell '{val}'")

    @enchant.register
    def _(val: int) -> None:
        print(f"Damage spell: {val} damage done")

    @enchant.register
    def _(val: str) -> None:
        print(f"Enchantment spell: {val} applied")

    @enchant.register
    def _(val: list) -> None:
        print("Multi-cast spell:")
        for item in val:
            print(f"spell applied on {item}")

    return enchant


def main() -> None:
    print("\nTesting spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Min: {spell_reducer(spells, 'min')}")

    print("\nTesting partial enchanter...")

    def base_enchantment(power: int, element: str, target: str) -> str:
        return f"{element} enchantment of power {power} applied to {target}"

    enchants = partial_enchanter(base_enchantment)
    print(enchants["fire_enchant"](target="Sword"))
    print(enchants["ice_enchant"](target="Shield"))
    print(enchants["lightning_enchant"](target="Staff"))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print(f"Fib(20): {memoized_fibonacci(20)}")

    print("\nTesting spell dispatcher...")
    dispatch = spell_dispatcher()
    dispatch(42)
    dispatch("Fireball")
    dispatch(["Shield", "Haste", "Bless"])


if __name__ == "__main__":
    main()
