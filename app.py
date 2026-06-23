from flask import Flask, render_template, request, redirect, url_for, session, flash
from auth.totp import generate_totp_secret, get_totp_uri, verify_totp
from auth.encryption import encrypt_data, decrypt_data
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Fake user database (using Mockaroo-style data)
users = {
    "manoj@internee.pk": {
        "password": encrypt_data("Admin1234"),
        "totp_secret": generate_totp_secret(),
        "name": "Manoj"
    }
}

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        if email in users:
            stored_password = decrypt_data(users[email]["password"])
            if stored_password == password:
                session["email"] = email
                session["2fa_verified"] = False
                return redirect(url_for("verify_2fa"))
        flash("Invalid email or password!", "danger")
    return render_template("login.html")

@app.route("/verify-2fa", methods=["GET", "POST"])
def verify_2fa():
    if "email" not in session:
        return redirect(url_for("login"))
    email = session["email"]
    secret = users[email]["totp_secret"]
    if request.method == "POST":
        token = request.form["token"]
        if verify_totp(secret, token):
            session["2fa_verified"] = True
            return redirect(url_for("dashboard"))
        flash("Invalid 2FA code! Try again.", "danger")
    return render_template("verify_2fa.html", secret=secret)

@app.route("/dashboard")
def dashboard():
    if "email" not in session or not session.get("2fa_verified"):
        return redirect(url_for("login"))
    email = session["email"]
    name = users[email]["name"]
    secret = users[email]["totp_secret"]
    totp_uri = get_totp_uri(secret, email)
    return render_template("dashboard.html", name=name, totp_uri=totp_uri, email=email)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)