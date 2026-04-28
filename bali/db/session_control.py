import functools
from typing import Tuple, TypeVar

from bali.db import db
from sqlalchemy import inspect
from sqlalchemy.exc import InvalidRequestError

__all__ = ["merge_session", "remove_session", "automatic_session_property"]

T = TypeVar("T")


def merge_session(obj: T) -> Tuple[T, bool]:
    pass


def remove_session(func):
    @functools.wraps(func)
    pass


class automatic_session_property:  # noqa
    def __init__(self, func):
        self._func = func
        self._copy_func_info()

    def _copy_func_info(self):
        pass

    def __get__(self, instance, _):
        if instance is None:
            return self

        this, is_merged = merge_session(instance)
        try:
            return self._func(this)
        finally:
            is_merged and db.session.remove()

    def __call__(self, func):
        return self.__get__(func, None)
