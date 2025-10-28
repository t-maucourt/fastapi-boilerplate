import typing

import fastapi
import pydantic


class UserModel(pydantic.BaseModel):
    username: str
    email: str
    full_name: str = ""
    permissions: list[str]


def get_user(x_user: dict = fastapi.Header(default_factory=dict)) -> UserModel:
    return UserModel(
        username=x_user.get("username", ""),
        email=x_user.get("email", ""),
        full_name=x_user.get("full_name", ""),
        permissions=x_user.get("permissions", []),
    )


User = typing.Annotated[UserModel, fastapi.Depends(get_user)]
