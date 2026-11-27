from ex3 import FlameFactory, TransformCreatureFactory
from ex4 import NormalStrategy, AggressiveStrategy, InvalidStrategyException


def battle(opponents):
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                fighters = [
                    (factory.create_base(), strategy)
                    for factory, strategy in (opponents[i], opponents[j])
                ]

                print()
                print("* Battle *")
                print(fighters[0][0].describe())
                print(" vs.")
                print(fighters[1][0].describe())
                print(" now fight!")

                for creature, strategy in fighters:
                    for action in strategy.act(creature):
                        print(action)
    except InvalidStrategyException as error:
        print(f"Battle error, aborting tournament: {error}")


def main():
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")
    battle([(flame, normal), (transform, aggressive)])
    print()

    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    battle([(transform, aggressive), (flame, aggressive)])
    print()

    print("Tournament 2 (multiple)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive), "
          "(Shiftling+Normal) ]")
    battle([(flame, normal), (transform, aggressive), (transform, normal)])


if __name__ == "__main__":
    main()
