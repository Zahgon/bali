import hashlib
from functools import wraps
from urllib.parse import quote

from .cache import cache

MARKER = object()


def cache_memoize(timeout):
    pass
