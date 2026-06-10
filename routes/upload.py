from flask import Blueprint, render_template, request
import os

from services.csv_service import process_csv

upload_bp = Blueprint("upload", __name__)

@upload_bp.route("/upload", methods=["GET", "POST"])
def upload_page():

    result = None

    if request.method == "POST":

        file = request.files["cdr_file"]

        filepath = os.path.join(
            "uploads",
            file.filename
        )

        file.save(filepath)

        result = process_csv(filepath)

    return render_template(
        "upload.html",
        result=result
    )