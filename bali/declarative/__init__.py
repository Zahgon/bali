import collections

import humps
import pydantic
from pydantic import BaseModel, create_model

from ..decorators import action
from ..resources import Resource, GENERIC_ACTIONS

__all__ = ["API"]


class ResourceFactory:
    def __init__(self, resource_name):
        self.resource_name = resource_name
        self._schema = None
        self._actions = []

        # dict response values store
        #
        # for example:
        #   ```python
        #   API("Greeter").get({'hello': 'world'})
        #   ```
        # it will stored in `self._dict_response_values`
        #   ```python
        #   {
        #       "get": {'hello': 'world'}
        #   }
        #   ```
        self._dict_response_values = {}

    def __call__(self, *args, **kwargs):
        @action()
        def list(self, *args, **kwargs):
            pass

        @action()
        def create(self, *args, **kwargs):
            pass

        @action()
        def get(self, pk):
            if "get" in self._factory._dict_response_values:
                return self._factory._dict_response_values["get"]

            return self._factory._schema.find(pk)

        @action()
        def update(self, *args, **kwargs):
            if "update" in self._factory._dict_response_values:
                return self._factory._dict_response_values["update"]

            raise NotImplementedError

        @action()
        def delete(self, *args, **kwargs):
            pass

        type_dict = self._get_resource_type_dict(locals())

        # noinspection PyUnresolvedReferences
        return type(
            f"{humps.pascalize(self.resource_name)}Resource",
            (Resource, ),
            type_dict,
        )

    def _push_action(self, actions):
        if not isinstance(actions, list):
            actions = [actions]
        for action_name in actions:
            if action_name not in self._actions:
                self._actions.append(action_name)

    def _get_resource_type_dict(self, contexts):
        # defined resource class members
        pass

    def schema(self, *args, **kwargs):
        """Declare schema

        if first argument is Pydantic, means schema is the Pydantic model

        :param args:
        :param kwargs:
        :return:
        """
        if args and isinstance(args[0], pydantic.main.ModelMetaclass):
            self._schema = args[0]
        return self

    def all(self, *args, **kwargs):
        pass

    def list(self, *args, **kwargs):
        pass

    def create(self, func):
        pass

    def get(self, *args, **kwargs):
        response = args[0]

        if isinstance(response, list):
            response = response[0]

        if isinstance(response, dict):
            # noinspection PyUnresolvedReferences
            schema_name = f"{humps.pascalize(self.resource_name)}Schema"
            self._schema = create_model(schema_name, **response)

            self._dict_response_values.update(get=args[0])

        self._push_action("get")
        return self

    def update(self, func):
        self._push_action("update")
        return self

    def delete(self, func):
        pass


class ModelSchema(BaseModel):
    """Declarative model schema

    Expected support in-memory/SQLAlchemy/Mongo backends

    """

    _storage = collections.OrderedDict()  # in-memory storage

    @classmethod
    def push(cls, id=None, **kwargs):
        """When condition provided, execute update, otherwise create"""
        pass

    @classmethod
    def pop(cls, id):
        pass

    @classmethod
    def find(cls, id=None):
        if not id:
            return [v for k, v in cls._storage.items()][:50]
        return cls._storage[id]


class DeclarativeAPI:
    def __init__(self):
        self.resources_factories = []
        self.schema = ModelSchema

    def __call__(self, *args, **kwargs):
        return self.define(args[0])

    def define(self, resource_name):
        pass

    def _clear(self):
        """Reset API values, most used in unittests"""
        pass


API = DeclarativeAPI()
