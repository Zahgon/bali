from contextlib import contextmanager

from .connection import db
from .models import context_auto_commit


@contextmanager
def transaction():
    pass
