from typing import Callable, Any
import functools
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    operations = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }

    if operation not in operations:
        raise ValueError(
            f"Unknown operation: '{operation}'. Expected one of "
            f"{list(operations.keys())}."
        )

    if not spells:
        return 0

    return functools.reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "fire_enchant": functools.partial(base_enchantment, 50, "fire"),
        "ice_enchant": functools.partial(base_enchantment, 50, "ice"),
        "lightning_enchant": functools.partial(
            base_enchantment, 50, "lightning"
        ),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def cast(spell: Any) -> str:
        return f"Unknown spell type: {type(spell).__name__}"

    @cast.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage dealt"

    @cast.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell} applied"

    @cast.register(list)
    def _(spell: list) -> str:
        results = [cast(s) for s in spell]
        return "Multi-cast: " + " | ".join(results)

    return cast


if __name__ == "__main__":
    try:
        print("Testing spell_reducer...")
        spells: list[int] = [1, 2, 3, 4, 5]
        print(spell_reducer(spells, "add"))
        print(spell_reducer(spells, "multiply"))
        print(spell_reducer(spells, "max"))
        print(spell_reducer(spells, "min"))

        print("\nTesting partial_enchanter...")

        def base_enchantment(power: int, element: str, target: str) -> str:
            return f"{element} enchantment ({power}) on {target}"

        enchants = partial_enchanter(base_enchantment)
        for name, func in enchants.items():
            print(f"{name}: {func('Sword')}")

        print("\nTesting memoized_fibonacci...")
        print(memoized_fibonacci(10))
        print(memoized_fibonacci(30))
        print(memoized_fibonacci.cache_info())

        print("\nTesting spell_dispatcher...")
        dispatcher = spell_dispatcher()
        print(dispatcher(42))
        print(dispatcher("fireball"))
        print(dispatcher([10, "ice", 5]))
        print(dispatcher(3.14))

    except ValueError as e:
        print(f"Error: {e}")