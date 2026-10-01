#!/usr/bin/env python
"""Django command-line utility."""

import os
import sys

from settings.conf import ENV_ID


def main() -> None:
    """Pick the settings module from BLOG_ENV_ID and run the command."""
    assert ENV_ID, "Environmental value is not set"
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"settings.env.{ENV_ID}")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Could not import Django. Is the virtual environment active?") from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
