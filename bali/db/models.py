"""Model included

`db.BaseModel` is the most common model.
If you don't use `db.BaseModel`, you can compose Mixins to `db.Model`

Import Mixins in your project examples:

    ```python
    from bali.db.models import GenericModelMixin, ManagerMixin
    ```

"""

from contextvars import ContextVar
from datetime import datetime
from typing import List, Dict

import pytz
from sqlalchemy import Column, DateTime, Boolean
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.inspection import inspect
from sqlalchemy.orm import reconstructor
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.exc import NoResultFound
from sqlalchemy.sql.functions import func
from sqlalchemy.types import TypeDecorator

from .managers import Manager, AsyncManager
from ..aio.sessions import session_is_async
from ..utils import timezone


class AwareDateTime(TypeDecorator):
    impl = DateTime

    @property
    def python_type(self):
        pass

    def process_result_value(self, value, _):
        pass

    def process_bind_param(self, value, _):
        pass


context_auto_commit: ContextVar[bool] = ContextVar(
    'context_auto_commit', default=True
)


def async_method_generate(self, attr):
    """Generate generic async methods"""
    pass


def get_base(db):
    pass


def get_base_model(db):
    pass


# expose the include models and model creator
# Out of the box base models
included_models = {
    'Base': get_base,
    'BaseModel': get_base_model,
}

# --------------------  Models Mixins  -------------------- #


class AsyncModelMixin:
    """
    Given model async supported

        ```python
        # async instance
        async_instance = Model(async=True)
        ```

    model method starts with prefix `async_`
    will transform to replace a copy replace the prefix

    for example, if you define a model with `async_foo`

        ```python
        class User(db.Base):
            async def foo(self):
                return 'sync result'

            async def async_foo(self):
                return 'async result'

        # call the method of async instance
        # it will return the "async result"
        user = User(async=True):
        assert user.foo() == 'async result'
        ```

    """
    @reconstructor
    def init_on_load(self):
        pass

    def _as_async(self):
        """Convert model instance to async model instance

        Here are the things to do:
        1. Bind async generic methods, like `save()`, `delete()`
        2. Removed async methods' prefix `async_`
        """
        pass


class GenericModelMixin:
    """Generic model include the following fields"""
    created_time = Column(DateTime, default=datetime.utcnow)
    updated_time = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    is_active = Column(Boolean, default=True)


class ManagerMixin:
    """ManagerMixin

    All sync method accessed by `io`
    All async method accessed by `aio`

    Sync examples:
        ```python
        # Sync
        User.io.first()
        # Async
        await User.aio.first()
        ```
    """
    io = Manager
    aio = AsyncManager
