from .creature_factory import CreatureFactory
from .transform_creatures import Shiftling, Morphagon


class TransformCreatureFactory(CreatureFactory):
    def create_base(self):
        return Shiftling()

    def create_evolved(self):
        return Morphagon()
