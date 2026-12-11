
import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "my_secret_key"

# Home / Login page
@app.route("/")
def home():
    return render_template("index.html")


# Login route
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        print("Username:", username)
        print("Password:", password)

        return f"""
            <h1>Login Successful!</h1>
            <p>Welcome, {username}</p>
            <a href="/">Go Back</a>
        """

    return render_template("index.html")


# Signup route
@app.route("/sign_up", methods=["GET", "POST"])
def sign_up():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        print("New Username:", username)
        print("New Password:", password)

        return f"""
            <h1>Signup Successful!</h1>
            <p>Welcome, {username}</p>
            <a href="/">Login Now</a>
        """

    return render_template("sign_up.html")


if __name__ == "__main__":
    app.run(
         host="127.0.0.1",
        port=5000,
        debug=True
    )
