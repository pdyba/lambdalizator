from lbz.misc import Singleton, deprecated


class AuthzCollector(metaclass=Singleton):
    def __init__(self) -> None:
        self.possible_permissions: dict = {}
        self._resource_name = ""
        self._guest_permissions: dict = {}

    def __repr__(self) -> str:
        return f"<AuthzCollector resource_name={self._resource_name}>"

    @property
    def resource_name(self) -> str:
        return self._resource_name

    @resource_name.setter
    def resource_name(self, resource_name: str) -> None:
        self._resource_name = resource_name

    @property
    def guest_permissions(self) -> dict:
        return self._guest_permissions

    @guest_permissions.setter
    def guest_permissions(self, guest_permissions: dict) -> None:
        self._guest_permissions = guest_permissions

    @deprecated(message="Use the resource_name setter instead", version="0.11.0")
    def set_resource(self, resource_name: str) -> None:
        self.resource_name = resource_name

    @deprecated(message="Use the guest_permissions setter instead", version="0.11.0")
    def set_guest_permissions(self, guest_permissions: dict) -> None:
        self.guest_permissions = guest_permissions

    def add_authz(self, permission_name: str) -> None:
        self.possible_permissions[permission_name] = None

    def dump(self) -> dict:
        return {
            self._resource_name: {
                "possible_permissions": self.possible_permissions,
                "guest_permissions": self._guest_permissions,
            }
        }

    def clean(self) -> None:
        self.possible_permissions = {}
        self._resource_name = ""
        self._guest_permissions = {}


authz_collector = AuthzCollector()
