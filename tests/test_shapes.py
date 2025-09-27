import pytest
import math
from shapes.shapes import Circle, Triangle
from shapes.exceptions import InvalidShapeError

class TestCircle:
    def test_area_positive_radius(self):
        assert math.isclose(Circle(1).area(), math.pi)
        assert math.isclose(Circle(10).area(), 100 * math.pi)

    def test_area_zero_radius(self):
        assert Circle(0).area() == 0

    def test_invalid_radius(self):
        with pytest.raises(InvalidShapeError, match="Радиус не может быть отрицательным."):
            Circle(-1)

class TestTriangle:
    def test_area_regular_triangle(self):
        # Египетский треугольник (3, 4, 5)
        assert math.isclose(Triangle(3, 4, 5).area(), 6.0)

    def test_area_equilateral_triangle(self):
        # Равносторонний треугольник
        side = 2
        expected_area = (math.sqrt(3) / 4) * (side ** 2)
        assert math.isclose(Triangle(2, 2, 2).area(), expected_area)

    def test_invalid_sides(self):
        # Отрицательная сторона
        with pytest.raises(InvalidShapeError, match="Длины сторон должны быть положительными."):
            Triangle(3, 4, -5)
        # Нулевая сторона
        with pytest.raises(InvalidShapeError, match="Длины сторон должны быть положительными."):
            Triangle(3, 4, 0)

    def test_nonexistent_triangle(self):
        # Нарушение неравенства треугольника
        with pytest.raises(InvalidShapeError, match="Такой треугольник не может существовать"):
            Triangle(1, 2, 5)

    def test_is_right_angled_true(self):
        # Египетский треугольник
        assert Triangle(3, 4, 5).is_right_angled()
        assert Triangle(5, 12, 13).is_right_angled()

    def test_is_right_angled_false(self):
        assert not Triangle(2, 2, 2).is_right_angled()
        assert not Triangle(5, 6, 7).is_right_angled()