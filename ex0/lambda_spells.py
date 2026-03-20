#! /usr/bin/env python3


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: "* " + x + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        "max_power": max(mages, key=lambda x: x["power"]),
        "min_power": min(mages, key=lambda x: x["power"]),
        "avg_power": sum(map(lambda x: x["power"], mages)) / len(mages)
        if len(mages)
        else 0,
    }


def main() -> None:
    artifacts = [
        {"name": "Earth Shield", "power": 88, "type": "relic"},
        {"name": "Water Chalice", "power": 95, "type": "weapon"},
        {"name": "Earth Shield", "power": 65, "type": "focus"},
        {"name": "Wind Cloak", "power": 72, "type": "relic"},
    ]
    mages = [
        {"name": "Kai", "power": 97, "element": "light"},
        {"name": "Alex", "power": 59, "element": "ice"},
        {"name": "Kai", "power": 58, "element": "light"},
        {"name": "Kai", "power": 77, "element": "light"},
        {"name": "Sage", "power": 98, "element": "fire"},
    ]

    spells = ["flash", "heal", "shield", "tsunami"]

    print("\nTesting Artifact Sorter...")
    print(artifact_sorter(artifacts))

    print("\nTesting Power Filter...")
    print(power_filter(artifacts, 60))

    print("\nTesting Spell Transformer...")
    print(spell_transformer(spells))

    print("\nTesting Mages Stats...")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
