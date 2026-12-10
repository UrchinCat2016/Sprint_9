from dataclasses import dataclass, field
from uuid import uuid4

from data import FIRST_NAME, LAST_NAME, RECIPE_PREFIX, USER_PASSWORD


@dataclass
class Secret:
    value: str = field(repr=False)


@dataclass
class User:
    email: str
    username: str
    password: str = field(repr=False)
    first_name: str = FIRST_NAME
    last_name: str = LAST_NAME
    id: int | None = None
    token: str = field(default="", repr=False)

    def payload(self):
        return {key: getattr(self, key) for key in (
            "email", "username", "password", "first_name", "last_name"
        )}


def make_user():
    email = f"sprint9-{uuid4().hex}@example.com"
    return User(email=email, username=email, password=USER_PASSWORD)


def make_recipe_name():
    return f"{RECIPE_PREFIX} {uuid4().hex[:12]}"
