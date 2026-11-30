from flask import Blueprint, jsonify, request

from ..repository import create_stall, get_stall, get_stalls
from ..schemas import StallCreate


stalls_bp = Blueprint("stalls", __name__)


@stalls_bp.get("/stalls")
def list_stalls():
    return jsonify(get_stalls())


@stalls_bp.get("/stalls/<int:stall_id>")
def get_one_stall(stall_id):
    stall = get_stall(stall_id)

    if stall is None:
        return jsonify({"error": "Stall not found"}), 404

    return jsonify(stall)


@stalls_bp.post("/stalls")
def add_stall():
    try:
        stall = StallCreate.model_validate(request.get_json())
    except Exception as error:
        return jsonify({"errors": str(error)}), 400

    created = create_stall(stall.model_dump())

    return jsonify(created), 201