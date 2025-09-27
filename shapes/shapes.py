from abc import ABC, abstractmethod
import math
from .exceptions import InvalidShapeError

class Shape(ABC):
    """Абстрактный базовый класс для всех геометрических фигур."""

    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры."""
        raise NotImplementedError


class Circle(Shape):
    """Представляет круг."""

    def __init__(self, radius: float):
        if radius < 0:
            raise InvalidShapeError("Радиус не может быть отрицательным.")
        self.radius = radius

    def area(self) -> float:
        """
        Вычисляет площадь круга по формуле π * r^2.
        """
        return math.pi * (self.radius ** 2)

class Triangle(Shape):
    """Представляет треугольник, заданный тремя сторонами."""

    def __init__(self, side_a: float, side_b: float, side_c: float):
        sides = sorted([side_a, side_b, side_c])
        if sides[0] <= 0:
            raise InvalidShapeError("Длины сторон должны быть положительными.")
        # Неравенство треугольника: сумма двух сторон должна быть больше третьей
        if sides[0] + sides[1] <= sides[2]:
            raise InvalidShapeError("Такой треугольник не может существовать (нарушено неравенство треугольника).")
        
        self.side_a, self.side_b, self.side_c = side_a, side_b, side_c

    def area(self) -> float:
        """
        Вычисляет площадь треугольника по формуле Герона.
        """
        s = (self.side_a + self.side_b + self.side_c) / 2
        return math.sqrt(s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c))

    def is_right_angled(self) -> bool:
        """
        Проверяет, является ли треугольник прямоугольным, используя теорему Пифагора.
        """
        sides = sorted([self.side_a, self.side_b, self.side_c])
        # Используем math.isclose() для сравнения чисел с плавающей точкой
        return math.isclose(sides[0]**2 + sides[1]**2, sides[2]**2)

# --- Пример использования полиморфизма ---
def calculate_total_area(shapes: list[Shape]) -> float:
    """
    Вычисляет общую площадь списка фигур, не зная их конкретных типов.
    Это и есть "вычисление без знания типа в compile-time".
    """
    return sum(shape.area() for shape in shapes)