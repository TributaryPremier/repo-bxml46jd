"""Comprehensive tests for fileutils.path_utils module."""

from src.fileutils.path_utils import (
    get_directory,
    get_extension,
    get_filename,
    is_absolute,
    join_paths,
    make_relative,
    normalize_path,
    split_extension,
)


class TestGetExtension:
    def test_simple_extension(self):
        assert get_extension("file.txt") == "txt"

    def test_multiple_dots(self):
        assert get_extension("archive.tar.gz") == "gz"

    def test_no_extension(self):
        assert get_extension("Makefile") == ""

    def test_hidden_file(self):
        # os.path.splitext treats .gitignore as filename with no extension
        assert get_extension(".gitignore") == ""

    def test_full_path(self):
        assert get_extension("/home/user/document.pdf") == "pdf"


class TestJoinPaths:
    def test_simple_join(self):
        assert join_paths("home", "user") == "home/user"

    def test_multiple_parts(self):
        assert join_paths("a", "b", "c") == "a/b/c"

    def test_absolute_second(self):
        assert join_paths("relative", "/absolute") == "/absolute"


class TestNormalizePath:
    def test_remove_double_dot(self):
        assert normalize_path("/home/user/../admin") == "/home/admin"

    def test_remove_redundant_separators(self):
        assert normalize_path("/home//user///docs") == "/home/user/docs"

    def test_single_dot(self):
        assert normalize_path("/home/./user") == "/home/user"


class TestGetFilename:
    def test_simple(self):
        assert get_filename("/home/user/file.txt") == "file.txt"

    def test_no_directory(self):
        assert get_filename("file.txt") == "file.txt"

    def test_trailing_slash(self):
        assert get_filename("/home/user/") == ""


class TestGetDirectory:
    def test_simple(self):
        assert get_directory("/home/user/file.txt") == "/home/user"

    def test_no_directory(self):
        assert get_directory("file.txt") == ""


class TestSplitExtension:
    def test_simple(self):
        assert split_extension("file.txt") == ("file", ".txt")

    def test_no_extension(self):
        assert split_extension("Makefile") == ("Makefile", "")

    def test_full_path(self):
        assert split_extension("/home/user/doc.pdf") == ("/home/user/doc", ".pdf")


class TestIsAbsolute:
    def test_absolute_unix(self):
        assert is_absolute("/home/user") is True

    def test_relative(self):
        assert is_absolute("relative/path") is False

    def test_dot_relative(self):
        assert is_absolute("./here") is False


class TestMakeRelative:
    def test_simple(self):
        result = make_relative("/home/user/docs/file.txt", "/home/user")
        assert result == "docs/file.txt"

    def test_same_path(self):
        result = make_relative("/home/user", "/home/user")
        assert result == "."
