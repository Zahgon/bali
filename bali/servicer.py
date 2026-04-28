"""
gRPC servicer
"""
import logging
from concurrent import futures

import grpc

logger = logging.getLogger('bali')


class ServicerNotFound(Exception):
    pass


class ServicerMethodNotFound(Exception):
    pass


def get_servicer(app):
    pass


# noinspection PyProtectedMember
def make_grpc_serve(app):
    pass
