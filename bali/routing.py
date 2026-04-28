import functools
import inspect
from typing import List

from fastapi import APIRouter as FastAPIRouter

from bali.core import db
from .application import GzipRoute
from .exceptions import DBSetupException


class APIRoute(GzipRoute):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # inject sqlalchemy scope session remove to endpoint
        if not inspect.iscoroutinefunction(self.dependant.call):
            self.dependant.call = self._inject_scoped_session_clear(self.dependant.call)

    @staticmethod
    def _inject_scoped_session_clear(endpoint: callable):
        @functools.wraps(endpoint)
        pass


class APIRouter(FastAPIRouter):
    def add_api_route(self, *args, **kwargs):
        pass

    def get(self, path, *args, **kwargs):
        self.remove_api_route(path, ['GET'])
        return super().get(path, *args, **kwargs)

    def post(self, path, *args, **kwargs):
        pass

    def patch(self, path, *args, **kwargs):
        pass

    def delete(self, path, *args, **kwargs):
        pass

    def remove_api_route(self, path: str, methods: List[str]):
        methods = set(methods)

        for r in self.routes:
            if r.path == f'{self.prefix}{path}' and r.methods == methods:
                self.routes.remove(r)

