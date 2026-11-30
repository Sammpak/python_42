from typing import Callable, Any, Tuple

# spells


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def arrows_of_ice(target: str, power: int) -> str:
    return f"Sending arrow of ice to {target} for {power} HP"


def tornado_winds(target: str, power: int) -> str:
    return f"Sending tornado of winds to {target} for {power} HP"


def wind_becomes_hellfire(target: str, power: int) -> str:
    return f"The wind becomes hellfire to {target} for {power} HP"


def zoltraak(target: str, power: int) -> str:
    return f"Zooltraak to {target} for {power} HP"

# callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined_spell(*target: Any) -> Tuple[Any, Any]:
        return (spell1(*target), spell2(*target))
    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def power_multi(*target: Any) -> Any:
        return base_spell(target[0], target[1] * multiplier)
    return power_multi


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def spell_fizzled(*target: Any) -> Any:
        return f"The spell for {target[0]} for {target[1]} failed"
    if condition():
        return spell
    return spell_fizzled


def spell_sequence(spells: list[Callable]) -> Callable:
    def all_spell(*target: Any) -> Tuple[Any, Any]:
        return [spell(target[0], target[1]) for spell in spells]
    return all_spell


def return_true() -> bool:
    return True


def return_false() -> bool:
    return False


if __name__ == "__main__":
    print("Testing spell combiner...")
    ultimate = spell_combiner(zoltraak, wind_becomes_hellfire)
    print(ultimate("Stark", 50))

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(arrows_of_ice, 3)
    print(mega_fireball("Stark", 10))

    print("Testing heal with true")
    healing = conditional_caster(return_true, heal)
    print(healing("Frieren", 100))

    print("Testing heal with false")
    healing = conditional_caster(return_false, heal)
    print(healing("Frieren", 100))

    print("Testing mutliple casting")
    spaming = spell_sequence([heal, arrows_of_ice,
                              tornado_winds, wind_becomes_hellfire,
                              zoltraak])
    print(spaming("Stark", 10))
