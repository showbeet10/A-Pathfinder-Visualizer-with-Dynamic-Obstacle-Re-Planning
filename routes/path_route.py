from flask import Blueprint

path_bp = Blueprint("path", __name__)

@path_bp.route("/find-path", methods=["POST"])
def find_path():
    return "Finding path"
