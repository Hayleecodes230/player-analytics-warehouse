# player-analytics-warehouse
A data engineering project that processes gaming match statistics using Python, PostgreSQL, SQL, and Docker.

This project demonstrates an ETL (Extract, Transform, Load) pipeline that extracts gaming match data from CSV files, transforms and cleans the data using Python, and loads it into a PostgreSQL relational database for analysis.

The goal of this project is to explore practical data engineering concepts, including data pipelines, relational database design, data transformation, and analytical SQL queries.

Project Overview

The Player Analytics Data Warehouse processes and stores gaming match statistics to make player performance analysis possible.

The project currently supports:

Extracting gaming match data from CSV files.

Cleaning and transforming raw data using Python.

Loading data into a PostgreSQL relational database.

Organizing player, match, and performance information into relational tables.

Analyzing player performance using SQL queries.

Running the application and database through Docker Compose.

Technologies Used

Technology

Purpose

Python 3.12

Data extraction, transformation, and loading

PostgreSQL 16

Relational database management

SQL

Database design and analytical queries

Docker

Application and database containerization

Docker Compose

Managing application and database services

Git

Version control

GitHub

Project hosting and documentation

Data Pipeline Architecture

The project follows an ETL architecture:

       CSV Gaming Dataset
               |
               v
       Python ETL Pipeline
               |
       +-------+-------+
       |       |       |
    Extract Transform Load
                       |
                       v
              PostgreSQL Database
                       |
                       v
                 SQL Analytics
                       |
                       v
              Player Performance
                   Analysis

Pipeline Explanation

1. Extract

Python reads raw gaming match statistics from a CSV file using the built-in csv module.

2. Transform

The extracted data is cleaned and transformed. This includes converting numerical values into integers, cleaning player names, and standardizing match results.

3. Load

The transformed data is inserted into PostgreSQL using the Psycopg database adapter.

The pipeline uses SQL conflict-handling logic to update existing records instead of creating duplicate records when it is run again.

Database Design

The PostgreSQL database contains three relational tables.

1. Players

Stores information about individual players.

Column

Description

player_id

Unique player identifier (Primary Key)

player_name

Player's name

region

Player's region

2. Matches

Stores information about individual gaming matches.

Column

Description

match_id

Unique match identifier (Primary Key)

match_date

Date of the match

game_mode

Game mode

duration_minutes

Match duration in minutes

3. Player Match Stats

Stores individual player performance statistics for each match.

Column

Description

player_id

References the Players table

match_id

References the Matches table

result

Match result (Win/Loss)

kills

Total kills

deaths

Total deaths

assists

Total assists

Database Relationships

Each player has a unique player ID.

Each match has a unique match ID.

Player performance records reference both players and matches.

The player_match_stats table uses a composite primary key consisting of player_id and match_id.

The database also uses foreign keys to maintain relationships between tables and indexes to support queries.

ETL Pipeline Implementation

The ETL pipeline is implemented in Python in src/load_data.py.

Extract

Reads match data from data/matches.csv.

Uses Python's csv.DictReader to read records.

Loads the extracted records into memory for processing.

Transform

Converts player IDs and match IDs into integers.

Converts kills, deaths, assists, and match durations into integers.

Removes unnecessary whitespace from player names.

Standardizes match result formatting.

Load

Connects to PostgreSQL using Psycopg.

Inserts player information into the players table.

Inserts match information into the matches table.

Inserts player performance statistics into player_match_stats.

Uses ON CONFLICT statements to update existing records.

Commits database changes after loading.

Database connection settings are supplied through environment variables rather than hardcoded credentials.

SQL Analytics

The project includes analytical SQL queries in sql/analytics.sql.

These queries demonstrate how the database can be used to analyze player performance.

Current analytical queries include:

Analysis

Description

Total Kills

Calculates each player's total kills

Win Percentage

Calculates the percentage of matches each player has won

K/D Ratio

Calculates each player's kill-to-death ratio

Average Assists

Calculates each player's average assists per match

These queries use SQL operations such as:

SELECT

JOIN

GROUP BY

ORDER BY

SUM()

AVG()

COUNT()

CASE WHEN

Project Structure

player-analytics-warehouse/
│
├── data/
│   └── matches.csv
│
├── sql/
│   ├── schema.sql
│   └── analytics.sql
│
├── src/
│   └── load_data.py
│
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

Running the Project

Prerequisites

Before running the project, make sure you have installed:

Docker Desktop

Git

1. Clone the Repository

git clone https://github.com/Hayleecodes230/player-analytics-warehouse.git

Navigate into the project directory:

cd player-analytics-warehouse

2. Configure Environment Variables

Create a file named .env in the main project directory.

Add the following:

POSTGRES_PASSWORD=your_local_password

Replace your_local_password with a password of your choice.

Important: The .env file contains database credentials and should never be uploaded to GitHub. It is excluded using .gitignore.

3. Build and Run the Containers

Run:

docker compose up --build

Docker Compose will:

Build the Python application image.

Start the PostgreSQL database.

Wait for the database health check to pass.

Run the Python ETL pipeline.

Load the CSV data into PostgreSQL.

4. Access the PostgreSQL Database

Open a terminal and run:

docker exec -it player_analytics_db psql -U analytics_user -d player_analytics

5. Run the Analytical SQL Queries

Inside the PostgreSQL terminal, execute:

\i /sql/analytics.sql

This runs the analytical queries and displays player performance statistics.

6. Stop the Containers

When finished, run:

docker compose down

The PostgreSQL data volume is preserved when containers are stopped this way.

Dataset

The project currently uses a small synthetic gaming dataset stored in data/matches.csv.

The dataset contains sample information about:

Player IDs and names.

Player regions.

Match dates and game modes.

Match results.

Kills, deaths, and assists.

Match durations.

The dataset is simulated and does not represent actual player statistics.

Future Improvements

Planned improvements for this project include:

Expanding the gaming dataset with additional match records.

Implementing automated data validation and error handling.

Adding automated tests for the ETL pipeline.

Developing an interactive player analytics dashboard.

Implementing automated pipeline scheduling.

Exploring query optimization and database performance.

Improving data processing efficiency as the dataset grows.

Skills Demonstrated

Through this project, I have developed practical experience with:

Building ETL data pipelines.

Python programming and data transformation.

PostgreSQL database management.

Relational database design.

Primary keys, foreign keys, and indexing.

SQL joins and aggregate functions.

Docker containerization.

Environment variable configuration.

Git and GitHub version control.
