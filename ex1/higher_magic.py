#! /usr/bin/env python3

from typing import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def wrapper(*args, **kwargs):
        return spell1(*args, **kwargs), spell2(*args, **kwargs)

    return wrapper


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def wrapper(*args, **kwargs):
        return multiplier * base_spell(*args, **kwargs)

    return wrapper


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def wrapper(*args, **kwargs):
        if condition(*args, **kwargs) is True:
            return spell(*args, **kwargs)
        return "Spell fizzled"

    return wrapper


def spell_sequence(spells: list[Callable]) -> Callable:
    def wrapper(*args, **kwargs):
        return [spell(*args, **kwargs) for spell in spells]

    return wrapper


def main() -> None:
    print("\nTesting spell combiner...")

    def fireball(target):
        return f"Fireball hits {target}"

    def heal(target):
        return f"Heals {target}"

    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon')}")

    print("\nTesting power amplifier...")

    def base_damage(target):
        return 10

    mega = power_amplifier(base_damage, 3)
    print(f"Original: {base_damage('Dragon')}, Amplified: {mega('Dragon')}")

    print("\nTesting conditional caster...")

    def is_enemy(target):
        return target == "Dragon"

    def attack(target):
        return f"Attacked {target}!"

    conditional = conditional_caster(is_enemy, attack)
    print(conditional("Dragon"))
    print(conditional("Ally"), "\n")

    print("Testing spell sequence...")
    spells = [
        lambda t: f"Shield on {t}",
        lambda t: f"Haste on {t}",
        lambda t: f"Bless on {t}",
    ]
    sequence = spell_sequence(spells)
    for result in sequence("Hero"):
        print(result)


if __name__ == "__main__":
    main()
