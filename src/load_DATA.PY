import os
import csv
import time
import psycopg

DB_HOST = os.getenv("DB_HOST", "database")
DB_NAME = os.getenv("DB_NAME", "player_analytics")
DB_USER = os.getenv("DB_USER", "analytics_user")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def connect_to_database():
    for attempt in range(10):
        try:
            connection = psycopg.connect(
                host=DB_HOST,
                dbname=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
                port=5432
            )
            print("Successfully connected to PostgreSQL!", flush=True)
            return connection
        except psycopg.OperationalError:
            print("Waiting for database...", flush=True)
            time.sleep(3)

    raise RuntimeError("Could not connect to database.")


def extract_data():
    print("Extracting gaming data...", flush=True)

    with open("data/matches.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    print(f"Extracted {len(data)} records.", flush=True)
    return data


def transform_data(data):
    print("Cleaning and transforming data...", flush=True)

    for row in data:
        row["player_id"] = int(row["player_id"])
        row["match_id"] = int(row["match_id"])
        row["kills"] = int(row["kills"])
        row["deaths"] = int(row["deaths"])
        row["assists"] = int(row["assists"])
        row["duration_minutes"] = int(row["duration_minutes"])
        row["result"] = row["result"].strip().capitalize()
        row["player_name"] = row["player_name"].strip()

    print("Data transformation complete!", flush=True)
    return data


def load_data(connection, data):
    print("Loading data into PostgreSQL...", flush=True)

    with connection.cursor() as cursor:
        for row in data:
            cursor.execute(
                """
                INSERT INTO players (player_id, player_name, region)
                VALUES (%s, %s, %s)
                ON CONFLICT (player_id)
                DO UPDATE SET
                    player_name = EXCLUDED.player_name,
                    region = EXCLUDED.region;
                """,
                (row["player_id"], row["player_name"], row["region"])
            )

            cursor.execute(
                """
                INSERT INTO matches
                (match_id, match_date, game_mode, duration_minutes)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (match_id)
                DO UPDATE SET
                    match_date = EXCLUDED.match_date,
                    game_mode = EXCLUDED.game_mode,
                    duration_minutes = EXCLUDED.duration_minutes;
                """,
                (
                    row["match_id"],
                    row["match_date"],
                    row["game_mode"],
                    row["duration_minutes"]
                )
            )

            cursor.execute(
                """
                INSERT INTO player_match_stats
                (player_id, match_id, result, kills, deaths, assists)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (player_id, match_id)
                DO UPDATE SET
                    result = EXCLUDED.result,
                    kills = EXCLUDED.kills,
                    deaths = EXCLUDED.deaths,
                    assists = EXCLUDED.assists;
                """,
                (
                    row["player_id"],
                    row["match_id"],
                    row["result"],
                    row["kills"],
                    row["deaths"],
                    row["assists"]
                )
            )

    connection.commit()
    print("All gaming data successfully loaded!", flush=True)


def main():
    connection = connect_to_database()

    try:
        data = extract_data()
        cleaned_data = transform_data(data)
        load_data(connection, cleaned_data)
    finally:
        connection.close()
        print("Database connection closed.", flush=True)


if __name__ == "__main__":
    main()
