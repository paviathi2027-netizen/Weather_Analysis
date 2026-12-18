import psycopg2
import os
import pandas as pd

DATABASE_URL = "postgresql://database_one_svvr_user:Ivi74nGWk4yWEFwkmZ4GL6MlHZjpZyW1@dpg-dcdo52bncjis73d7m7r0-a.oregon-postgres.render.com/database_one_svvr"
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



df = pd.read_csv("Weather_Analysis/weather_database.csv")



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

for row in df.itertuples(index=False, name=None):
    cursor.execute(insert_query, row)

conn.commit()


print("New weather record inserted successfully!")

cursor.close()
conn.close()

