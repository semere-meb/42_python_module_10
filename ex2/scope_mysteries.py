#! /usr/bin/env python3

from typing import Any, Callable


def mage_counter() -> Callable:
    count = 0

    def wrapper(*args, **kwargs) -> int:
        nonlocal count
        count += 1
        return count

    return wrapper


def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power

    def wrapper(additional_power) -> int:
        nonlocal power
        power += additional_power
        return power

    return wrapper


def enchantment_factory(enchantment_type: str) -> Callable:

    def wrapper(item_name: str) -> str:
        return enchantment_type + " " + item_name

    return wrapper


def memory_vault() -> dict[str, Callable]:
    vault = {}

    def store(key: Any, value: Any) -> None:
        vault[key] = value

    def recall(key: Any) -> Any:
        return vault.get(key, "Memory not found")

    return {"store": store, "recall": recall}


def main() -> None:
    print("Testing mage counter...")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"After +50: {accumulator(50)}")
    print(f"After +30: {accumulator(30)}")
    print(f"After +20: {accumulator(20)}")

    print("\nTesting enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    vault["store"]("spell", "Fireball")
    vault["store"]("mage", "python")
    print(vault["recall"]("spell"))
    print(vault["recall"]("mage"))
    print(vault["recall"]("unknown"))


if __name__ == "__main__":
    main()
