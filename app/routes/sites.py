
from flask import Blueprint, current_app, g, jsonify, request

from ..auth import login_required
from ..guards import check_owner, visible
from ..repository import SiteHasVisits, SiteNotFound, SiteStore
from ..schemas import SiteIn, SitePatch


sites_bp = Blueprint("sites", __name__)


VALID_KINDS = {
    "home",
    "hostel",
    "shop",
    "school",
    "office",
}


def store():
    return SiteStore(current_app.config["DATA_FILE"])


@sites_bp.get("/sites")
@login_required
def list_sites():
    sites = visible(store().all())

    return jsonify(sites)


@sites_bp.post("/sites")
@login_required
def create_site():
    user = g.current_user

    if user["role"] != "customer":
        return jsonify({"detail": "customers only"}), 403

    body = request.get_json(silent=True)

    try:
        site = SiteIn.model_validate(body)
    except Exception as error:
        return jsonify({"detail": str(error)}), 400

    if site.kind not in VALID_KINDS:
        return jsonify({"detail": "invalid site kind"}), 422

    data = site.model_dump()

    data["name"] = data["name"].strip()
    data["estate"] = data["estate"].strip()

    if len(data["name"]) < 2:
        return jsonify({"detail": "name must contain at least 2 characters"}), 422

    if "owner_id" in (body or {}):
        return jsonify({"detail": "owner_id is not allowed"}), 400

    data["owner_id"] = user["id"]

    created = store().add(data)

    return jsonify(created), 201


@sites_bp.get("/sites/<int:site_id>")
@login_required
def get_site(site_id):
    try:
        site = store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    if not check_owner(site):
        return jsonify({"detail": "forbidden"}), 403

    return jsonify(site)


@sites_bp.patch("/sites/<int:site_id>")
@login_required
def update_site(site_id):
    try:
        site = store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    if not check_owner(site):
        return jsonify({"detail": "forbidden"}), 403

    body = request.get_json(silent=True)

    try:
        patch = SitePatch.model_validate(body)
    except Exception as error:
        return jsonify({"detail": str(error)}), 400

    data = patch.model_dump(exclude_unset=True)

    if not data:
        return jsonify({"detail": "no fields to update"}), 400

    if any(value is None for value in data.values()):
        return jsonify({"detail": "null values are not allowed"}), 400

    if "kind" in data and data["kind"] not in VALID_KINDS:
        return jsonify({"detail": "invalid site kind"}), 422

    if "name" in data:
        data["name"] = data["name"].strip()

        if len(data["name"]) < 2:
            return jsonify(
                {"detail": "name must contain at least 2 characters"}
            ), 422

    if "estate" in data:
        data["estate"] = data["estate"].strip()

    try:
        updated = store().update(site_id, data)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    return jsonify(updated)


@sites_bp.delete("/sites/<int:site_id>")
@login_required
def delete_site(site_id):
    try:
        site = store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    if not check_owner(site):
        return jsonify({"detail": "forbidden"}), 403

    try:
        deleted = store().delete(site_id)
    except SiteHasVisits:
        return jsonify(
            {"detail": "site with visits cannot be deleted"}
        ), 409
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    return jsonify(deleted)
