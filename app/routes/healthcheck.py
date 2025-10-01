from flask import Blueprint

healthcheck_bp = Blueprint("healthcheck", __name__)

@healthcheck_bp.route("/", methods=["GET"])
def healthcheck():
    return {"status": "ok", "message": "API rodando com MVC!"}
