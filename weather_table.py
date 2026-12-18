import psycopg2
import os

DATABASE_URL = os.environ.get("postgresql://database_one_svvr_user:Ivi74nGWk4yWEFwkmZ4GL6MlHZjpZyW1@dpg-dcdo52bncjis73d7m7r0-a/database_one_svvr")

conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS weather (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL UNIQUE,
    temperature_mean FLOAT,
    temperature_max FLOAT,
    temperature_min FLOAT,
    precipitation FLOAT,
    rain FLOAT,
    humidity FLOAT,
    wind_speed FLOAT,
    wind_direction FLOAT,
    sunshine_duration FLOAT,
    weather_code INTEGER
);
"""

cursor.execute(create_table_query)

conn.commit()

print("Weather table created successfully!")

cursor.close()
conn.close()


import psycopg2
import os

DATABASE_URL = os.environ.get("DATABASE_URL")

conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

insert_query = """
INSERT INTO weather (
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
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (date) DO NOTHING;
"""

data = (
    "2023-01-04",
    5.1,
    12.4,
    -0.5,
    1.2,
    1.2,
    72,
    8.7,
    290,
    28500.50,
    61
)

cursor.execute(insert_query, data)

conn.commit()

print("New weather record inserted successfully!")

cursor.close()
conn.close()


import pandas as pd
from flask import send_file
from io import BytesIO

@app.route("/export_weather")
def export_weather():

    conn = psycopg2.connect(DATABASE_URL)

    query = "SELECT * FROM weather ORDER BY date;"

    df = pd.read_sql(query, conn)

    conn.close()

    # Convert DataFrame to CSV in memory
    output = BytesIO()
    output.write(df.to_csv(index=False).encode("utf-8"))
    output.seek(0)

    return send_file(
        output,
        mimetype="text/csv",
        as_attachment=True,
        download_name="weather_data.csv"
    )