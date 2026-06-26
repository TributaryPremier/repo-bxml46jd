"""Path manipulation utilities."""

import os


def get_extension(filepath: str) -> str:
    """Return the file extension (without the dot).

    Returns an empty string if there is no extension.
    """
    _, ext = os.path.splitext(filepath)
    return ext.lstrip(".")


def join_paths(*parts: str) -> str:
    """Join path components intelligently."""
    return os.path.join(*parts)


def normalize_path(path: str) -> str:
    """Normalize a file path (resolve .., remove redundant separators)."""
    return os.path.normpath(path)


def get_filename(filepath: str) -> str:
    """Return the filename from a full path."""
    return os.path.basename(filepath)


def get_directory(filepath: str) -> str:
    """Return the directory portion of a path."""
    return os.path.dirname(filepath)


def split_extension(filepath: str) -> tuple[str, str]:
    """Split a filepath into base and extension.

    Returns:
        A tuple of (base_path, extension) where extension includes the dot.
    """
    return os.path.splitext(filepath)


def is_absolute(path: str) -> bool:
    """Check if a path is absolute."""
    return os.path.isabs(path)


def make_relative(path: str, base: str) -> str:
    """Make a path relative to a base path.

    Raises:
        ValueError: If the path is not under the base.
    """
    try:
        return os.path.relpath(path, base)
    except ValueError:
        raise ValueError(f"Cannot make {path} relative to {base}")
