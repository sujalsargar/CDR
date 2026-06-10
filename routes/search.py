from flask import Blueprint, render_template, request
from services.analytics import search_number

search_bp = Blueprint("search", __name__)

@search_bp.route("/search", methods=["GET", "POST"])
def search():

    result = None

    if request.method == "POST":
        number = request.form["number"]
        result = search_number(number)

    return render_template(
        "search.html",
        result=result
    )