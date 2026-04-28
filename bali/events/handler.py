import logging
import socket
import time
import traceback
from itertools import groupby

from kombu import Connection, Queue, connections, Exchange

REGISTER_EVENT_CALLBACKS = []
REGISTER_EVENT_TYPES = []

logger = logging.getLogger('bali')


class Callback:
    def __init__(self, queue, callback, connection):
        self._queue = queue
        self._callback = callback
        self._connection = connection

    def __str__(self):
        return f'{self._connection}/{self._queue.name}'

    @property
    def connection(self):
        pass

    @property
    def queue(self):
        pass

    @property
    def callback(self):
        pass


def register_callback(event_type, callback):
    pass


def get_connection(amqp_address):
    pass


def handle():
    pass
