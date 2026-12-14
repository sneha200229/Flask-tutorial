from flask import Blueprint

users_bp = Blueprint("users", __name__, url_prefix="/users")
# products here  Flask uses this name to identify the Blueprint. It is also used when generating URLs. url_for("products.products")


@users_bp.route("/")
def users():
    return "Users page"


@users_bp.route("/profile")
def profile():
    return "profile page"
