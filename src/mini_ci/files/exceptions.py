class FileNotFound(Exception):
    """The file does not exist."""


class FileCorrupted(Exception):
    """The file is damaged, or cannot be read from / written to."""
