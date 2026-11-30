
from functools import wraps

from flask import g, jsonify


STAFF = ("technician", "manager")


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = getattr(g, "current_user", None)

            if user is None:
                return jsonify(
                    {"detail": "authentication required"}
                ), 401

            if user.get("role") not in roles:
                return jsonify(
                    {"detail": "forbidden"}
                ), 403

            return view(*args, **kwargs)

        return wrapped

    return decorator


def check_owner(site):
    user = getattr(g, "current_user", None)

    if user is None:
        return False

    if user.get("role") in STAFF:
        return True

    return site.get("owner_id") == user.get("id")


def visible(sites):
    user = getattr(g, "current_user", None)

    if user is None:
        return []

    if user.get("role") in STAFF:
        return sites

    return [
        site
        for site in sites
        if site.get("owner_id") == user.get("id")
    ]
