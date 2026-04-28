import asyncio
import logging
from functools import wraps
from importlib import import_module
from typing import Callable

from fastapi import FastAPI

__all__ = ["add_background_tasks", "run_every"]

logger = logging.getLogger('bali')
background_tasks = set()


def add_background_tasks(app: FastAPI, module="tasks"):
    pass


def run_every(seconds: float):
    pass
