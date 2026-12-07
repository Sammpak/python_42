from typing import Any


def artifact_sorter(artifacts: list[dict[str, str]]) -> list[dict[str, str]]:
    return sorted(artifacts,
                  key=lambda artifact: artifact['power'],
                  reverse=True)


def power_filter(mages: list[dict[str, int]],
                 min_power: int) -> list[dict[str, int]]:
    return list[dict[str, int]](filter(lambda mages:
                                       mages["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "* " + s + " *", spells))


def mage_stats(mages: list[dict[str, float]]) -> dict[str, float]:
    powers = [mage['power'] for mage in mages]
    return {
        'max_power': max(powers),
        'min_power': min(powers),
        'avg_power': round(sum(powers) / len(powers), 2),
    }


if __name__ == "__main__":
    print("")
    print("Testing artifact sorter...")

    a1: dict[str, Any] = {"name": "Samuel", "power": 12, "type": "Fire"}
    a2: dict[str, Any] = {"name": "Bob", "power": 6, "type": "Water"}
    a3: dict[str, Any] = {"name": "Zeri", "power": 62, "type": "Electrik"}

    mages: list[dict[str, Any]] = [a1, a2, a3]

    result: list[dict[str, Any]] = artifact_sorter(mages)
    for r in result:
        print(f"{r}")
    print(" ")

    result_2: list[dict[str, Any]] = power_filter(mages, 13)
    for r in result_2:
        print(f"{r}")
    print(" ")

    spell: list[str] = ["fire", "water", "somethings cool"]
    new_super_spell: list[str] = spell_transformer(spell)
    print(f"{new_super_spell}")
    print("")

    stats: dict[str, float] = mage_stats(mages)
    for key, value in stats.items():
        print(f"{key}: {value}")
