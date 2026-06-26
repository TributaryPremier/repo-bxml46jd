"""Comprehensive tests for mathutils.geometry module."""

import math

import pytest

from src.mathutils.geometry import (
    circle_area,
    circle_circumference,
    cylinder_volume,
    rectangle_area,
    rectangle_perimeter,
    sphere_volume,
    triangle_area,
)


class TestCircleArea:
    def test_unit_circle(self):
        assert abs(circle_area(1) - math.pi) < 1e-10

    def test_zero_radius(self):
        assert circle_area(0) == 0

    def test_large_radius(self):
        assert abs(circle_area(5) - 25 * math.pi) < 1e-10

    def test_negative_radius(self):
        with pytest.raises(ValueError):
            circle_area(-1)


class TestCircleCircumference:
    def test_unit_circle(self):
        assert abs(circle_circumference(1) - 2 * math.pi) < 1e-10

    def test_zero_radius(self):
        assert circle_circumference(0) == 0

    def test_negative_radius(self):
        with pytest.raises(ValueError):
            circle_circumference(-1)


class TestRectangleArea:
    def test_simple(self):
        assert rectangle_area(3, 4) == 12

    def test_square(self):
        assert rectangle_area(5, 5) == 25

    def test_zero_dimension(self):
        assert rectangle_area(0, 5) == 0

    def test_negative_width(self):
        with pytest.raises(ValueError):
            rectangle_area(-1, 5)

    def test_negative_height(self):
        with pytest.raises(ValueError):
            rectangle_area(5, -1)


class TestRectanglePerimeter:
    def test_simple(self):
        assert rectangle_perimeter(3, 4) == 14

    def test_square(self):
        assert rectangle_perimeter(5, 5) == 20

    def test_negative(self):
        with pytest.raises(ValueError):
            rectangle_perimeter(-1, 5)


class TestTriangleArea:
    def test_simple(self):
        assert triangle_area(6, 4) == 12

    def test_zero_base(self):
        assert triangle_area(0, 5) == 0

    def test_negative_base(self):
        with pytest.raises(ValueError):
            triangle_area(-1, 5)

    def test_negative_height(self):
        with pytest.raises(ValueError):
            triangle_area(5, -1)


class TestSphereVolume:
    def test_unit_sphere(self):
        expected = (4 / 3) * math.pi
        assert abs(sphere_volume(1) - expected) < 1e-10

    def test_zero_radius(self):
        assert sphere_volume(0) == 0

    def test_negative_radius(self):
        with pytest.raises(ValueError):
            sphere_volume(-1)


class TestCylinderVolume:
    def test_simple(self):
        expected = math.pi * 4 * 5  # pi * r^2 * h = pi * 2^2 * 5
        assert abs(cylinder_volume(2, 5) - expected) < 1e-10

    def test_zero_radius(self):
        assert cylinder_volume(0, 5) == 0

    def test_zero_height(self):
        assert cylinder_volume(3, 0) == 0

    def test_negative_radius(self):
        with pytest.raises(ValueError):
            cylinder_volume(-1, 5)

    def test_negative_height(self):
        with pytest.raises(ValueError):
            cylinder_volume(2, -1)
