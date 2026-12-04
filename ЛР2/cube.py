from lab_python_oop.figure import Figure


class Cube(Figure):
    """Класс для представления куба."""

    def __init__(self, side):
        super().__init__("Куб")
        self.side = side

    @property
    def side(self):
        """Возвращает длину стороны куба."""
        return self.__side

    @side.setter
    def side(self, value):
        """Устанавливает длину стороны с проверкой."""
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Длина стороны должна быть положительным числом")
        self.__side = value

    def volume(self):
        """Вычисляет объём куба."""
        return self.__side ** 3

    def surface_area(self):
        """Вычисляет площадь поверхности куба."""
        return 6 * self.__side ** 2

    def get_type(self):
        """Переопределяет метод родительского класса."""
        return "Куб (правильный гексаэдр)"

    def __str__(self):
        return f"{self.get_type()}, сторона: {self.__side}"
