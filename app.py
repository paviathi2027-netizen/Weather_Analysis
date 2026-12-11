
import os
from flask import Flask, render_template, request, redirect, url_for, flash
import psycopg2


app = Flask(__name__)
app.secret_key = "my_secret_key"

DATABASE_URL = "postgresql://database_one_svvr_user:Ivi74nGWk4yWEFwkmZ4GL6MlHZjpZyW1@dpg-dcdo52bncjis73d7m7r0-a/database_one_svvr"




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

        conn = psycopg2.connect(DATABASE_URL)

        # Create cursor
        cursor = conn.cursor()

        create_table_query = """
         SELECT * FROM users
        WHERE username = %s AND password = %s
        """

        cursor.execute(create_table_query, (username, password))

        data = cursor.fetchone()
      
        cursor.close()
        conn.close()
        
        if data:
            return render_template("dashboard.html")
           
        else:
            return redirect(url_for('home'))
        
    return render_template("index.html")


# Signup route
@app.route("/sign_up", methods=["GET", "POST"])
def sign_up():

    if request.method == "POST":
        
         # Connect to database
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()

        username = request.form.get("username")
        password = request.form.get("password")
        user = [(username,password)]
        query = """
                INSERT INTO users (username, password)
                VALUES (%s, %s);
                """
        cursor.execute(query, (username, password))

        conn.commit()

        cursor.close()
        conn.close()
    return render_template("sign_up.html")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
