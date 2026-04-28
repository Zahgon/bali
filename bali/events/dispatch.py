from kombu import Connection, Queue, Exchange

from .event import Event
from ..core import _settings


def dispatch(event: Event, amqp_name: str = ''):
    pass
