from abc import ABC, abstractmethod


class Figure(ABC):
    """Базовый абстрактный класс геометрической фигуры."""

    def __init__(self, name):
        self.__name = name  # Приватный атрибут — название фигуры

    @property
    def name(self):
        """Возвращает название фигуры."""
        return self.__name

    @name.setter
    def name(self, value):
        """Устанавливает название фигуры с проверкой."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название фигуры не может быть пустым")
        self.__name = value

    @abstractmethod
    def volume(self):
        """Вычисляет объём фигуры."""
        pass

    @abstractmethod
    def surface_area(self):
        """Вычисляет площадь поверхности фигуры."""
        pass

    def get_type(self):
        """Возвращает тип геометрической фигуры."""
        return self.name

    def __str__(self):
        return f"Геометрическая фигура: {self.get_type()}"
