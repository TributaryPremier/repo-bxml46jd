"""Geometry calculations."""

import math


def circle_area(radius: float) -> float:
    """Return the area of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * radius ** 2


def circle_circumference(radius: float) -> float:
    """Return the circumference of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 2 * math.pi * radius


def rectangle_area(width: float, height: float) -> float:
    """Return the area of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Width and height cannot be negative")
    return width * height


def rectangle_perimeter(width: float, height: float) -> float:
    """Return the perimeter of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Width and height cannot be negative")
    return 2 * (width + height)


def triangle_area(base: float, height: float) -> float:
    """Return the area of a triangle.

    Raises:
        ValueError: If base or height is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("Base and height cannot be negative")
    return 0.5 * base * height


def sphere_volume(radius: float) -> float:
    """Return the volume of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return (4 / 3) * math.pi * radius ** 3


def cylinder_volume(radius: float, height: float) -> float:
    """Return the volume of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height cannot be negative")
    return math.pi * radius ** 2 * height
