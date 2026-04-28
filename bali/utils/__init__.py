import asyncio
from datetime import datetime, date
from decimal import Decimal
from enum import Enum

import pytz
from google.protobuf import json_format

from .dateparse import *
from .timezone import StrTzInfoType, make_aware, is_aware


class ProtobufParser(json_format._Parser):  # noqa
    def _ConvertValueMessage(self, value, message, path=''):
        """Convert a JSON representation into Value message."""
        pass


class ProtobufPrinter(json_format._Printer):  # noqa
    def _FieldToJsonObject(self, field, value):
        """Converts field value according to Proto3 JSON Specification."""
        pass


def MessageToDict(  # noqa
        message,
        including_default_value_fields=False,
        preserving_proto_field_name=False,
        use_integers_for_enums=False,
        descriptor_pool=None,
        float_precision=None,
):
    printer = ProtobufPrinter(
        including_default_value_fields,
        preserving_proto_field_name,
        use_integers_for_enums,
        descriptor_pool,
        float_precision=float_precision
    )
    return printer._MessageToJsonObject(message)  # noqa


def ParseDict(  # noqa
    js_dict,
    message,
    ignore_unknown_fields=False,
    descriptor_pool=None,
):
    # json_format._Parser introduced `max_recursion_depth` args
    # from `protobuf 3.20`
    try:
        parser = ProtobufParser(
            ignore_unknown_fields, descriptor_pool, max_recursion_depth=100
        )
        parser.ConvertMessage(js_dict, message, '')
    except TypeError:
        # Compatible protobuf < 3.20
        parser = ProtobufParser(ignore_unknown_fields, descriptor_pool)
        parser.ConvertMessage(js_dict, message)

    return message


def get_beginning_datetime(
    *,
    year: int,
    month: int = 1,
    day: int = 1,
    timezone: StrTzInfoType = None,
    is_dst: bool = False,
) -> datetime:
    pass


def sync_exec(coro):
    pass
