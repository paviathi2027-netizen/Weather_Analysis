
import os
from flask import Flask, render_template, request, redirect, url_for, flash
import psycopg2
import os

app = Flask(__name__)
app.secret_key = "my_secret_key"


DATABASE_URL = os.environ.get("DATABASE_URL")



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


@app.route("/weather", methods=["GET", "POST"])
def weather():

    if request.method == "POST":

        # Get data from HTML form
        date = request.form.get("date")
        temperature_mean = request.form.get("temperature_mean")
        temperature_max = request.form.get("temperature_max")
        temperature_min = request.form.get("temperature_min")
        precipitation = request.form.get("precipitation")
        rain = request.form.get("rain")
        humidity = request.form.get("humidity")
        wind_speed = request.form.get("wind_speed")
        wind_direction = request.form.get("wind_direction")
        sunshine_duration = request.form.get("sunshine_duration")
        weather_code = request.form.get("weather_code")

        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()

        insert_query = """
        INSERT INTO weather (
            date, temperature_mean, temperature_max,
            temperature_min, precipitation, rain, humidity,
            wind_speed, wind_direction, sunshine_duration,
            weather_code
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (date) DO NOTHING
        RETURNING id;
        """

        data = (
            date,
            temperature_mean,
            temperature_max,
            temperature_min,
            precipitation,
            rain,
            humidity,
            wind_speed,
            wind_direction,
            sunshine_duration,
            weather_code
        )

        try:
            cursor.execute(insert_query, data)
            result = cursor.fetchone()
            conn.commit()

            if result:
                return "Weather record inserted successfully!"

            return "A weather record already exists for this date!"

        except (Exception, psycopg2.Error) as e:
            conn.rollback()
            return f"Error: {e}"

        finally:
            cursor.close()
            conn.close()

    return render_template("weather.html")


@app.route("/weatherdata")
def get_data():
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM weather
        ORDER BY date;
    """)

    weather_data = cursor.fetchall()

    # Calculate summary statistics
    cursor.execute("""
        SELECT
            COUNT(*),
            ROUND(AVG(temperature_mean)::numeric, 2),
            ROUND(MAX(temperature_max)::numeric, 2),
            ROUND(AVG(humidity)::numeric, 2)
        FROM weather;
    """)

    stats = cursor.fetchone()

    # Prepare chart data
    chart_dates = [str(row[1]) for row in weather_data]
    mean_temps = [row[2] for row in weather_data]
    max_temps = [row[3] for row in weather_data]
    min_temps = [row[4] for row in weather_data]
    rainfall = [row[5] for row in weather_data]

    cursor.close()
    conn.close()

    return render_template(
        "Weather_data.html",
        weather_data=weather_data,
        total_records=stats[0],
        avg_temp=stats[1] or 0,
        max_temp=stats[2] or 0,
        avg_humidity=stats[3] or 0,
        chart_dates=chart_dates,
        mean_temps=mean_temps,
        max_temps=max_temps,
        min_temps=min_temps,
        rainfall=rainfall
    )



if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
