import math
from lab_python_oop.figure import Figure


class Tetrahedron(Figure):
    """Класс для представления правильного тетраэдра."""

    def __init__(self, side):
        super().__init__("Тетраэдр")
        self.side = side

    @property
    def side(self):
        """Возвращает длину ребра тетраэдра."""
        return self.__side

    @side.setter
    def side(self, value):
        """Устанавливает длину ребра с проверкой."""
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Длина ребра должна быть положительным числом")
        self.__side = value

    def volume(self):
        """Вычисляет объём правильного тетраэдра."""
        return self.__side ** 3 * math.sqrt(2) / 12

    def surface_area(self):
        """Вычисляет площадь поверхности правильного тетраэдра."""
        return math.sqrt(3) * self.__side ** 2

    def __str__(self):
        return f"Тетраэдр, длина ребра: {self.__side}"
