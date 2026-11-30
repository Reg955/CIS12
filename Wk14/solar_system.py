from sun import Sun
from planet import Planet

class SolarSystem:
    def __init__(self):
        self._the_sun: Sun | None = None
        self._planets: list[Planet] = []

    def add_planet(self, new_planet: Planet) -> None:
        pass

    def add_sun(self, the_sun: Sun) -> None:
        pass

    def show_planets(self) -> None:
        pass

    def move_planets(self) -> None:
        pass


