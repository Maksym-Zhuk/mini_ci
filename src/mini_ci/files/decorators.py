import functools
import logging
import os

LOG_FILE = os.path.join(".mini_ci", "events.log")


def logged(exception, mode="console", logfile=LOG_FILE):
    """Log `exception` raised in the decorated method (mode: 'console' | 'file') and re-raise it."""
    if mode not in ("console", "file"):
        raise ValueError("mode must be 'console' or 'file'")
    logger = logging.getLogger(f"logged.{mode}")
    if not logger.handlers:
        if mode == "console":
            logger.addHandler(logging.StreamHandler())
        else:
            os.makedirs(os.path.dirname(logfile) or ".", exist_ok=True)
            logger.addHandler(logging.FileHandler(logfile, encoding="utf-8"))
        logger.setLevel(logging.INFO)

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
            except exception as e:
                logger.error("%s failed: %s: %s", func.__qualname__, type(e).__name__, e)
                raise
            logger.info("%s ok", func.__qualname__)
            return result
        return wrapper
    return decorator
