from flask import Blueprint

products_bp = Blueprint("products", __name__, url_prefix="/products")


@products_bp.route("/")
def products():
    return "This is products page"


@products_bp.route("/info")
def info():
    return "Information"
