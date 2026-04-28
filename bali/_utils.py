import re
from typing import Callable, Any

from grpc import Server
from pydantic import BaseModel


def singleton(cls):
    pass


ServiceAdderNamePattern = re.compile(r"^add_.*_to_server$")


def get_service_adder(module) -> Callable[[object, Server], None]:
    pass


def pluralize(noun):
    """pluralize a given word

    ref:
    https://www.codespeedy.com/program-that-pluralize-a-given-word-in-python/

    :param noun:
    :return:
    """
    pass


def parse_dict(item: Any, schema: BaseModel = None):
    """Parse model instance, schema, dict to dict"""
    if isinstance(item, dict):
        return item

    # Transform model instance to schema
    if hasattr(item, '_sa_instance_state'):
        if not schema:
            raise ValueError(
                "Model instance can't parse to dict without schema"
            )
        return schema.from_orm(item).dict()

    return item.dict()
