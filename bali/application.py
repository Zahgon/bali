import gzip
import inspect
import logging
import sys
from importlib import import_module
from typing import Callable

import typer
import uvicorn
from fastapi import FastAPI, Request, Response
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.routing import APIRoute
from fastapi_migrate import Migrate
from fastapi_pagination import add_pagination
from starlette.middleware.cors import CORSMiddleware

from ._utils import singleton
from .cli import entry
from .middlewares import process_middleware
from .servicer import get_servicer, make_grpc_serve
from .utils import sync_exec

logger = logging.getLogger('bali')


class GzipRequest(Request):
    async def body(self) -> bytes:
        pass


class GzipRoute(APIRoute):
    def get_route_handler(self) -> Callable:
        pass


@singleton
class Bali:
    def __init__(self, base_settings=None, proto_dir="protos", **kwargs):
        """
        :param base_settings: base settings
        :param proto_dir: protobuf definition directory,
                            eg: protos='proto.api.v1'
        :param kwargs: other settings
        """
        self.base_settings = base_settings or {}
        self.kwargs = kwargs
        self.title = kwargs.get('title', 'Bali')

        # http host+port
        self.http_host = kwargs.get('http_host', '0.0.0.0')  # 127. still works
        self.http_port = kwargs.get('http_port', 8000)

        # rpc host+port
        self.rpc_host = kwargs.get('rpc_host', '[::]')
        self.rpc_port = kwargs.get('rpc_port', 9080)

        self._app = None

        self._pb2 = None
        self._pb2_grpc = None
        self._rpc_servicer = None
        self._proto_dir = proto_dir  # default protobuf definition directory

        # Create FastAPI instance ref to `self._app`
        self.http()

        # Construct a ServiceServicer class ref to `self._rpc_servicer`
        self.rpc()

        self.resolve_declarative()

    def __getattribute__(self, attr, *args, **kwargs):
        try:
            return super().__getattribute__(attr)
        except AttributeError:
            return getattr(self._app, attr)

    async def __call__(self, scope, receive, send) -> None:
        await self._app.__call__(scope, receive, send)  # pragma: no cover

    @property
    def pb2(self):
        pass

    @property
    def pb2_grpc(self):
        pass

    @property
    def rpc_servicer(self):
        pass

    def _launch_http(self):
        pass

    async def _launch_rpc(self):
        """Launch RPC process

        `rpc_service` is the module contains gRPC components
            (a ServiceServicer class and a serve function,
            both of them is optional).
            can be a class or function, when it's a function,
            it will be called directly.

            ServiceServicer class example:

            ```python
            class FooService(pb2_grpc.FooServiceServicer):
                def GetFoo(self, request, context):
                    schema = FooResource().get(request, context)
                    return json_format.ParseDict(schema.dict(), pb2.FooEntity())
            ```

            serve function example:

            ```python
            def serve():
                port = 9080
                server = grpc.server(
                    futures.ThreadPoolExecutor(max_workers=10),
                    interceptors=[ProcessInterceptor()],
                )
                pb2_grpc.add_FooServiceServicer_to_server(FooService(), server)
                server.add_insecure_port(f'[::]:{port}')
                server.start()
                server.wait_for_termination()
            ```

            ServiceServicer will compose with registered resources

        """
        pass

    def _launch_event(self):
        pass

    def settings(self, **kwargs):
        pass

    def http(self):
        """load FastAPI to instance"""
        pass

    def rpc(self):
        pass

    def launch(
            self,
            http: bool = False,
            rpc: bool = False,
            event: bool = False,
            shell: bool = False,
    ):
        """Bali App entry for version < 4.0"""
        pass

    def register(self, resources_cls, with_http=True, with_rpc=True):
        pass

    def resolve_declarative(self):
        """Resolve declarative APIs"""
        pass

    def start(self):
        # Integrated FastAPI-Migrate
        pass
