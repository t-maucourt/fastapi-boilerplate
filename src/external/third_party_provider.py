import abc
import time
import typing

import fastapi


class ThirdPartyProviderInterface(abc.ABC):
    @abc.abstractmethod
    def get_info(self) -> dict:
        pass

    @abc.abstractmethod
    def add_data(self, data: dict) -> dict:
        pass


class ThirdPartyProviderX(ThirdPartyProviderInterface):
    def get_info(self) -> dict:
        return {"info": "Information about the third party provider"}

    def add_data(self, data: dict) -> dict:
        time.sleep(1)
        return {"inserted": True, "data": data}


def get_third_party_provider() -> ThirdPartyProviderInterface:
    return ThirdPartyProviderX()


# Annotation allowing to be injected at the HTTP layer (endpoint)
ThirdPartyProvider = typing.Annotated[ThirdPartyProviderInterface, fastapi.Depends(get_third_party_provider)]
