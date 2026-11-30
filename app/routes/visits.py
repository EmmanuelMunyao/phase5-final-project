
from datetime import date

from flask import Blueprint, current_app, g, jsonify, request

from ..auth import login_required
from ..guards import check_owner
from ..repository import (
    SiteNotFound,
    SiteStore,
    TooManyRooms,
    UnknownPest,
    VisitNotFound,
)
from ..schemas import VisitIn


visits_bp = Blueprint("visits", __name__)


def store():
    return SiteStore(current_app.config["DATA_FILE"])


@visits_bp.get("/sites/<int:site_id>/visits")
@login_required
def list_visits(site_id):
    try:
        site = store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    if not check_owner(site):
        return jsonify({"detail": "forbidden"}), 403

    return jsonify(store().visits(site_id))


@visits_bp.post("/sites/<int:site_id>/visits")
@login_required
def create_visit(site_id):
    user = g.current_user

    if user["role"] not in ("technician", "manager"):
        return jsonify({"detail": "staff only"}), 403

    try:
        store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    body = request.get_json(silent=True)

    try:
        visit = VisitIn.model_validate(body)
    except Exception as error:
        return jsonify({"detail": str(error)}), 400

    if visit.day > date.today():
        return jsonify({"detail": "day cannot be after today"}), 400

    try:
        created = store().add_visit(
            site_id,
            visit.model_dump(),
            current_app.config["CALLOUT_FEE_KSH"],
            user["id"],
        )
    except UnknownPest:
        return jsonify({"detail": "unknown pest"}), 422
    except TooManyRooms:
        return jsonify(
            {"detail": "rooms treated cannot exceed site rooms"}
        ), 409
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    return jsonify(created), 201


@visits_bp.get("/sites/<int:site_id>/visits/<int:number>")
@login_required
def get_visit(site_id, number):
    try:
        site = store().get(site_id)
    except SiteNotFound:
        return jsonify({"detail": "site not found"}), 404

    if not check_owner(site):
        return jsonify({"detail": "forbidden"}), 403

    try:
        visit = store().visit(site_id, number)
    except VisitNotFound:
        return jsonify({"detail": "visit not found"}), 404

    return jsonify(visit)
