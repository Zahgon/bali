import warnings
from concurrent import futures

import grpc

from ._utils import get_service_adder
from .interceptors import ProcessInterceptor


class GRPCTestBase:
    warnings.warn(
        '`GRPCTestBase` is deprecated and will be removed in v3.5',
        DeprecationWarning,
    )
    server = None
    server_class = None  # must provided in inherit class
    port = 50001

    service_target = 'localhost'  # grpc channel target address
    pb2 = None
    pb2_grpc = None

    def setup_class(self):
        pass

    def teardown_class(self):
        pass
