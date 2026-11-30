
from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class In(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Out(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SiteIn(In):
    name: str = Field(min_length=2)
    kind: str
    estate: str = Field(min_length=2, max_length=40)
    rooms: int = Field(ge=1, le=300)


class SitePatch(In):
    name: str | None = None
    kind: str | None = None
    estate: str | None = None
    rooms: int | None = Field(default=None, ge=1, le=300)

    @field_validator("name", "kind", "estate", "rooms", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Send a value, or leave the field out.")
        return value


class SiteQuery(BaseModel):
    model_config = ConfigDict(extra="ignore")

    page: int = Field(default=1, ge=1)
    per_page: int = Field(default=10, ge=1, le=100)
    kind: str | None = None
    estate: str | None = None
    sort: str = "id"

    @field_validator("sort")
    @classmethod
    def validate_sort(cls, value):
        if value not in {"id", "rooms", "-rooms"}:
            raise ValueError("Sort must be id, rooms or -rooms.")
        return value


class VisitIn(In):
    pest: str
    rooms_treated: int = Field(ge=1, le=300)
    visited_on: date


class RegisterIn(In):
    email: EmailStr
    password: str = Field(min_length=8)
    name: str = Field(min_length=2)


class LoginIn(In):
    email: EmailStr
    password: str


class ProfilePatch(In):
    name: str | None = None

    @field_validator("name", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Send a value, or leave the field out.")
        return value


class UserPatch(In):
    role: str | None = None
    active: bool | None = None

    @field_validator("role", mode="before")
    @classmethod
    def validate_role(cls, value):
        if value is None:
            raise ValueError("Send a value, or leave the field out.")
        if value not in {"customer", "technician", "manager"}:
            raise ValueError("Invalid role.")
        return value

    @field_validator("active", mode="before")
    @classmethod
    def validate_active(cls, value):
        if value is None:
            raise ValueError("Send a value, or leave the field out.")
        if type(value) is not bool:
            raise ValueError("active must be true or false.")
        return value


class Site(Out):
    estate: str
    id: int
    kind: str
    name: str
    owner_id: int
    rooms: int


class SitePage(Out):
    items: list[Site]
    page: int
    per_page: int
    total: int


class Visit(Out):
    charge_ksh: int
    n: int
    pest: str
    re_entry_hours: int
    rooms_treated: int
    site_id: int
    technician_id: int
    visited_on: date


class VisitList(Out):
    items: list[Visit]


class Pest(Out):
    name: str
    price_per_room: int
    re_entry_hours: int


class PestList(Out):
    items: list[Pest]


class User(Out):
    id: int
    email: EmailStr
    name: str
    role: str
    active: bool


class Account(Out):
    active: bool
    email: EmailStr
    id: int
    name: str
    role: str


class AccountList(Out):
    items: list[Account]


class Tokens(Out):
    access_token: str
    refresh_token: str
    user: User


class AccessToken(Out):
    access_token: str


class Detail(Out):
    detail: str


class Problem(Out):
    status: int
    detail: str
