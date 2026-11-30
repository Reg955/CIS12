class Planet:
    def __init__(self, name: str, radius: float, mass: float,
                 distance: float, x: float, y: float,
                 vel_x: float, vel_y: float):
        self._name = name
        self._radius = radius
        self._mass = mass
        self._distance = distance
        self._x = x
        self._y = y
        self._vel_x = vel_x
        self._vel_y = vel_y

    def get_mass(self) -> float:
        pass

    def get_distance(self) -> float:
        pass

    def get_x_pos(self) -> float:
        pass

    def get_x_vel(self) -> float:
        pass

    def get_y_pos(self) -> float:
        pass

    def get_y_vel(self) -> float:
        pass

    def set_x_vel(self, new_x_vel: float) -> None:
        pass

    def set_y_vel(self, new_y_vel: float) -> None:
        pass

    def move_to(self, new_x: float, new_y: float) -> None:
        pass

    def __str__(self) -> str:
        pass
