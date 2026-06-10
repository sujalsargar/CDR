from flask import Flask, render_template, redirect, session
from config import SECRET_KEY
from routes.auth import auth_bp
from routes.upload import upload_bp
from routes.search import search_bp
from services.analytics import get_dashboard_stats

app = Flask(__name__)
app.secret_key = SECRET_KEY

app.register_blueprint(auth_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(search_bp)

@app.route("/")
def home():

    if "user_id" in session:
        return redirect("/dashboard")

    return redirect("/login")


@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    stats = get_dashboard_stats()

    return render_template(
        "dashboard.html",
        stats=stats,
        username=session.get("username")
    )


if __name__ == "__main__":
    app.run(debug=True)