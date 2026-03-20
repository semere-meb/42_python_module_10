#! /usr/bin/env python3

from datetime import datetime
from functools import wraps
from typing import Any, Callable


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}")
        start = datetime.now()
        result = func(*args, **kwargs)
        difference = datetime.now() - start
        print(f"Spell completed in {difference.seconds} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable | str:
        @wraps(func)
        def wrapper(self, spell_name: str, power: int, *args, **kwargs) -> Any:
            if power < min_power:
                return "Insufficient power for this spell"
            return func(self, spell_name, power, *args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        "Spell failed, retrying...",
                        f"(attempt {attempt}/{max_attempts})",
                    )
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c.isspace() for c in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with power {power}"


def main() -> None:
    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        return "Fireball cast!"

    result = fireball()
    print(f"Result: {result}\n")

    print("Testing power validator...")

    @power_validator(10)
    def lightning(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"

    print(lightning(None, "Lightning", 15))
    print(lightning(None, "Lightning", 5))

    print("\nTesting retry spell...")
    attempts = 0

    @retry_spell(3)
    def unstable_spell() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise Exception("Spell unstable!")
        return "Spell stabilized!"

    print(retry_spell(3)(unstable_spell)())

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Merlin"))
    print(MageGuild.validate_mage_name("Al"))
    print(MageGuild.validate_mage_name("Mage 42"))

    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))


if __name__ == "__main__":
    main()
