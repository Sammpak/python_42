from ex0 import CreatureFactory, FlameFactory, AquaFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    try:
        base = factory.create_base()
        evolved = factory.create_evolved()
    except Exception as e:
        print(f"Factory error: {e}")
        return
    for creature in (base, evolved):
        print(creature.describe())
        print(creature.attack())


def test_battle(factory_1: CreatureFactory,
                factory_2: CreatureFactory) -> None:
    print("Testing battle")
    try:
        fighter_1 = factory_1.create_base()
        fighter_2 = factory_2.create_base()
    except Exception as e:
        print(f"Battle error: {e}")
        return
    print(fighter_1.describe())
    print(" vs.")
    print(fighter_2.describe())
    print(" fight!")
    print(fighter_1.attack())
    print(fighter_2.attack())


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()

    test_factory(flame_factory)
    print()
    test_factory(aqua_factory)
    print()
    test_battle(flame_factory, aqua_factory)
