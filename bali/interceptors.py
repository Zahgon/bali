"""
gRPC interceptors
"""
import grpc
import logging

from google.protobuf import json_format

from bali.core import db

from typing import Callable, Any
from grpc_interceptor import ServerInterceptor
from .core import _settings

logger = logging.getLogger('bali')


class ProcessInterceptor(ServerInterceptor):
    def setup(self):
        pass

    def teardown(self):
        pass

    @staticmethod
    def log(request, method_name, log_type):
        pass

    def intercept(
        self,
        method: Callable,
        request: Any,
        context: grpc.ServicerContext,
        method_name: str,
    ) -> Any:
        """
        
        :param method:
        :param request:
        :param context:
        :param method_name:
        :return:
        """
        pass
