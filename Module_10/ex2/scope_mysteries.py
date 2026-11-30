from typing import Callable, Any, Tuple


def mage_counter() -> Callable:
    count: int = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    power: int = initial_power

    def add_value(*target: int) -> int:
        nonlocal power
        power += int(target[0])
        return power
    return add_value


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchanted(*target: str) -> str:
        return enchantment_type + " " + target[0]
    return enchanted


def store(value: int):
    print(f"recall {value}")


def recall(value: int):
    print(f"recall {value}")


def memory_vault() -> dict[str, Callable]:
    dictionary: dict[str, int]
    def manage_dict(*target: Callable) -> dict[str, int]:
        return ""
    # store
    # recall

    return manage_dict


if __name__ == "__main__":
    print("Testing mage counter...")
    # a
    counter_a = mage_counter()
    print(f"counter_a call : {counter_a()}")
    # b
    counter_b = mage_counter()
    print(f"counter_b call : {counter_b()}")
    # a
    print(f"counter_a call : {counter_a()}")

    print("Testing acumulator...")
    spell_a = spell_accumulator(120)
    print(f"Base 120, add 20: {spell_a(20)}")
    spell_b = spell_accumulator(-12)
    print(f"Base -12, add 3: {spell_b(3)}")

    print("Testing enchantment factory...")
    flaming_sword = enchantment_factory("flaming")
    print(flaming_sword("sword"))
    print(flaming_sword("shield"))

    stack = memory_vault()
    print(stack(store(42)))
    print(stack(recall(42)))
