import math
from lab_python_oop.figure import Figure


class Cylinder(Figure):
    """Класс для представления цилиндра."""

    def __init__(self, radius, height):
        super().__init__("Цилиндр")
        self.radius = radius
        self.height = height

    @property
    def radius(self):
        """Возвращает радиус цилиндра."""
        return self.__radius

    @radius.setter
    def radius(self, value):
        """Устанавливает радиус с проверкой."""
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self.__radius = value

    @property
    def height(self):
        """Возвращает высоту цилиндра."""
        return self.__height

    @height.setter
    def height(self, value):
        """Устанавливает высоту с проверкой."""
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Высота должна быть положительным числом")
        self.__height = value

    def volume(self):
        """Вычисляет объём цилиндра."""
        return math.pi * self.__radius ** 2 * self.__height

    def surface_area(self):
        """Вычисляет площадь полной поверхности цилиндра."""
        return 2 * math.pi * self.__radius * (
            self.__radius + self.__height
        )

    def __str__(self):
        return (
            f"Цилиндр, радиус: {self.__radius}, "
            f"высота: {self.__height}"
        )
