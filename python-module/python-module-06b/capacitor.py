from ex3 import TransformCreatureFactory


def test_transform_factory(factory):
    print("Testing Creature with transform capability")

    for label, creature in (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ):
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def main():
    test_transform_factory(TransformCreatureFactory())


if __name__ == "__main__":
    main()
