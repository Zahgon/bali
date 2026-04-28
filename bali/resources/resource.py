"""Bali Resource

A Resource layer base class to handle FastAPI and gRPC requests and responses

Resource's method input is Pydantic schema

"""

from collections import OrderedDict
from typing import Optional

import humps
from fastapi import HTTPException, status
from fastapi_pagination import LimitOffsetPage
from google.protobuf import message
from pydantic import BaseModel

from .generic_routes import *
from .._utils import pluralize
from ..routing import APIRouter
from ..schemas import ResultResponse, model_to_schema

__all__ = ['GENERIC_ACTIONS', 'Resource', 'pre_process']

GENERIC_ACTIONS = [
    'list',
    'get',
    'create',
    'update',
    'delete',
]


# noinspection PyUnresolvedReferences
class ResourceMeta(type):
    @property
    def _http_endpoint(self):
        pass

    def _get_rpc_object(self, action):
        """The object being manipulated"""
        pass


class Resource(metaclass=ResourceMeta):
    """Base Resource

    Generic Actions is get, list, create, update, delete
    """

    # Resource's name, should automatic recognition is not provided
    name = None
    plural_name = None

    # http_endpoint is `prefix` args for FastAPI include_router
    http_endpoint = None

    schema = None
    filters = []
    permission_classes = []

    _actions = OrderedDict()

    def __init__(self, request=None, context=None, response_message=None):
        self._request = request
        self._context = context
        self._response_message = response_message

        self._is_rpc = isinstance(self._request, message.Message)
        self._is_http = not self._is_rpc

        self.auth = BaseModel()

    # noinspection PyMethodFirstArgAssignment
    @classmethod
    def as_router(cls):
        pass

    # noinspection PyMethodFirstArgAssignment
    @classmethod
    def as_servicer(cls, app):
        pass


def pre_process(resource_cls):
    """Preprocess Resource"""
    pass


# noinspection PyUnresolvedReferences
class Generator:
    @property
    def resource_name(self):
        pass

    @property
    def primary_key(self):
        pass


# noinspection PyShadowingBuiltins,PyUnresolvedReferences,PyProtectedMember
# noinspection PyShadowingNames,DuplicatedCode
class RouterGenerator(Generator):
    """
    Generator FastAPI router from Resource class
    """
    def __init__(self, cls):
        self.cls = cls
        self.router = APIRouter()
        self._ordered_filters = self._get_ordered_filters()

    def __call__(self):

        # To fixed generic get action `/item/{id}` conflict with
        # custom action `/item/hello`,
        # must make sure get action `/item/{id}` is below custom action
        actions = sorted(
            self.cls._actions.keys(), key=lambda x: x in GENERIC_ACTIONS
        )

        # noinspection PyProtectedMember
        for action in actions:
            extra = self.cls._actions.get(action)
            if not hasattr(self.cls, action):
                continue
            self.add_route(action, extra)
        return self.router

    def check_permissions(self, resource):
        pass

    def _get_ordered_filters(self):
        pass

    def get_endpoint(
        self, action, detail=False, methods=list, schema_in_annotation=None
    ):
        """Convert Resource instance method to FastAPI endpoint"""
        pass

    def add_route(self, action, extra):
        pass


# noinspection PyProtectedMember
class ServicerGenerator(Generator):
    """
    Generator gRPC servicer from Resource class
    """
    def __init__(self, cls):
        self.cls = cls

    def __call__(self, app):
        self.app = app
        actions = sorted(
            self.cls._actions.keys(), key=lambda x: x in GENERIC_ACTIONS
        )

        # noinspection PyProtectedMember
        for action in actions:
            extra = self.cls._actions.get(action)
            if not hasattr(self.cls, action):
                continue
            self.add_servicer(action, extra)

    def add_servicer(self, action, extra):

        pass
