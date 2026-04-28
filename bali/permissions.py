from pydantic import BaseModel


class BasePermission:
    """
    A base class from which all permission classes should inherit.
    """
    def __init__(self, resource):
        self.resource = resource

    def check(self):
        pass

    def has_permission(self):
        """
        Return `True` if permission is granted, `False` otherwise.
        """
        pass

    def process_auth(self):
        # self.resource.auth = BaseModel()
        pass
