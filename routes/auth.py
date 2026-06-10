from flask import Blueprint, render_template, request, redirect, session
from werkzeug.security import check_password_hash
from models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.find_by_username(username)

        if user and check_password_hash(user["password"], password):

            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect("/dashboard")

        error = "Invalid Username or Password"

    return render_template(
        "login.html",
        error=error
    )


@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect("/login")