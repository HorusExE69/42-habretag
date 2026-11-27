from ex3.transform_capability import TransformCapability
from .battle_strategy import BattleStrategy
from .exceptions import InvalidStrategyException


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature):
        return isinstance(creature, TransformCapability)

    def act(self, creature):
        if not self.is_valid(creature):
            raise InvalidStrategyException(
                f"Invalid Creature '{creature.name}' "
                "for this aggressive strategy"
            )

        return [creature.transform(), creature.attack(), creature.revert()]
