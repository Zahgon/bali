"""Generic Routes

Generic routes include list/get/create/update/delete
Used by `resource.RouterGenerator`

# TODO: Optimized boilerplate code

"""

import inspect
import logging
import typing
from typing import Callable

from fastapi import Request

from ..paginate import paginate
from ..schemas import ListRequest


# --- Utilities functions for route handler ---
def pick_route(func, async_route, route):
    """Pick coroutine or generic function for route"""
    pass


# noinspection PyUnresolvedReferences,PyProtectedMember
def list_(router_generator) -> Callable:
    """
    list action default using fastapi-pagination to process paginate
    """
    pass


def get_(router_generator) -> Callable:
    pass


def create_(router_generator) -> Callable:
    pass


def update_(router_generator) -> Callable:
    pass


def delete_(router_generator) -> Callable:
    pass
