import logging
import sys

from app.core.config import settings


def setup_logging() -> None:
    """Set up logging configuration."""
    format_string = "[%(asctime)s] | %(name)s - %(levelname)s : %(message)s"
    logging.basicConfig(
        level=logging.DEBUG if settings.debug else logging.INFO,
        format=format_string,
        handlers=[logging.StreamHandler(sys.stdout)],
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance."""
    return logging.getLogger(name)