
import json
import os
import tempfile
from pathlib import Path


PESTS = [
    {
        "name": "bedbugs",
        "price_per_room": 1500,
        "re_entry_hours": 6,
    },
    {
        "name": "cockroaches",
        "price_per_room": 800,
        "re_entry_hours": 4,
    },
    {
        "name": "termites",
        "price_per_room": 2500,
        "re_entry_hours": 12,
    },
    {
        "name": "rats",
        "price_per_room": 1000,
        "re_entry_hours": 2,
    },
    {
        "name": "mosquitoes",
        "price_per_room": 600,
        "re_entry_hours": 2,
    },
]


class SiteNotFound(LookupError):
    pass


class VisitNotFound(LookupError):
    pass


class UnknownPest(ValueError):
    pass


class TooManyRooms(ValueError):
    pass


class SiteHasVisits(ValueError):
    pass


class EmailTaken(ValueError):
    pass


class DamagedStore(ValueError):
    pass


class SiteStore:
    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        try:
            with self.path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            raise DamagedStore("data store is damaged") from error

        required = {
            "next_id",
            "next_user_id",
            "pests",
            "sites",
            "visits",
            "users",
        }

        if not isinstance(data, dict) or not required.issubset(data):
            raise DamagedStore("data store is damaged")

        return data

    def save(self, data):
        self.path.parent.mkdir(parents=True, exist_ok=True)

        fd, temp_name = tempfile.mkstemp(
            dir=self.path.parent,
            prefix=f".{self.path.name}.",
            suffix=".tmp",
        )

        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
                file.write("\n")

            os.replace(temp_name, self.path)
        except Exception:
            try:
                os.unlink(temp_name)
            except OSError:
                pass
            raise

    def pests(self):
        return self.load()["pests"]

    def all(self):
        return self.load()["sites"]

    def get(self, site_id):
        for site in self.all():
            if site["id"] == site_id:
                return site
        raise SiteNotFound(f"site {site_id} not found")

    def add(self, fields):
        data = self.load()

        site = dict(fields)
        site["id"] = data["next_id"]
        data["next_id"] += 1

        data["sites"].append(site)
        self.save(data)

        return site

    def update(self, site_id, fields):
        data = self.load()

        for site in data["sites"]:
            if site["id"] == site_id:
                site.update(fields)
                self.save(data)
                return site

        raise SiteNotFound(f"site {site_id} not found")

    def delete(self, site_id):
        data = self.load()

        for index, site in enumerate(data["sites"]):
            if site["id"] == site_id:
                if any(
                    visit["site_id"] == site_id
                    for visit in data["visits"]
                ):
                    raise SiteHasVisits(
                        f"site {site_id} has visits"
                    )

                deleted = data["sites"].pop(index)
                self.save(data)
                return deleted

        raise SiteNotFound(f"site {site_id} not found")

    def visits(self, site_id):
        self.get(site_id)

        return [
            visit
            for visit in self.load()["visits"]
            if visit["site_id"] == site_id
        ]

    def visit(self, site_id, number):
        for visit in self.visits(site_id):
            if visit["number"] == number:
                return visit

        raise VisitNotFound(
            f"visit {number} at site {site_id} not found"
        )

    def add_visit(self, site_id, fields, callout_ksh, technician_id):
        data = self.load()

        site = next(
            (item for item in data["sites"] if item["id"] == site_id),
            None,
        )

        if site is None:
            raise SiteNotFound(f"site {site_id} not found")

        pest_name = fields["pest"]

        pest = next(
            (
                item
                for item in data["pests"]
                if item["name"] == pest_name
            ),
            None,
        )

        if pest is None:
            raise UnknownPest(pest_name)

        rooms_treated = fields["rooms_treated"]

        if rooms_treated > site["rooms"]:
            raise TooManyRooms(
                "rooms treated cannot exceed site rooms"
            )

        existing = [
            visit
            for visit in data["visits"]
            if visit["site_id"] == site_id
        ]

        number = len(existing) + 1
        charge = callout_ksh + (
            rooms_treated * pest["price_per_room"]
        )

        visit = dict(fields)
        visit.update(
            {
                "site_id": site_id,
                "number": number,
                "technician_id": technician_id,
                "charge_ksh": charge,
                "re_entry_hours": pest["re_entry_hours"],
            }
        )

        data["visits"].append(visit)
        self.save(data)

        return visit

    def users(self):
        return self.load()["users"]

    def get_user(self, user_id):
        for user in self.users():
            if user["id"] == user_id:
                return user
        return None

    def get_user_by_email(self, email):
        email = email.lower()

        for user in self.users():
            if user["email"].lower() == email:
                return user

        return None

    def add_user(self, fields):
        data = self.load()

        email = fields["email"].lower()

        if any(
            user["email"].lower() == email
            for user in data["users"]
        ):
            raise EmailTaken("email already registered")

        user = dict(fields)
        user["id"] = data["next_user_id"]
        data["next_user_id"] += 1

        data["users"].append(user)
        self.save(data)

        return user

    def update_user(self, user_id, fields):
        data = self.load()

        for user in data["users"]:
            if user["id"] == user_id:
                user.update(fields)
                self.save(data)
                return user

        return None
