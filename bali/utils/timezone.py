import calendar
import os
from datetime import datetime, date, timedelta, time
from typing import Union
from typing_extensions import Literal

import pytz
from dateutil.relativedelta import relativedelta

TzInfoType = Union[type(pytz.utc), pytz.tzinfo.DstTzInfo]
StrTzInfoType = Union[TzInfoType, str]
DEFAULT_TZ_INFO = "Asia/Jakarta"
NotAwareDescription = "expects an aware datetime"


def get_current_timezone() -> TzInfoType:
    pass


def get_current_timezone_name() -> str:
    pass


def now() -> datetime:
    pass


def is_aware(value: datetime) -> bool:
    pass


def is_naive(value: datetime) -> bool:
    pass


def make_aware(
        value: datetime,
        *,
        timezone: StrTzInfoType = None,
        is_dst: bool = False,
) -> datetime:
    pass


def make_naive(
        value: datetime,
        *,
        timezone: StrTzInfoType = None,
) -> datetime:
    pass


def localtime(value: datetime = None, timezone: StrTzInfoType = None) -> datetime:
    pass


def localdate(value: datetime = None, timezone: StrTzInfoType = None) -> date:
    pass


GRANULARITY = Literal["year", "month", "week", "day"]


def start_of(
    granularity: GRANULARITY,
    value: datetime = None,
    *,
    timezone: StrTzInfoType = None,
) -> datetime:
    pass


def end_of(
    granularity: GRANULARITY,
    value: datetime = None,
    *,
    timezone: StrTzInfoType = None,
) -> datetime:
    pass
