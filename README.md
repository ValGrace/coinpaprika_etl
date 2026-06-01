# CoinPaprika ETL

## Project Description

This project is a lightweight ETL pipeline that retrieves cryptocurrency market data for a predefined list of coins from the CoinPaprika API, normalizes the JSON response using `pandas`, and loads the results into a PostgreSQL database.

## Setup Instructions

1. Clone the repository.
2. Install Python dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Create a `.env` file with the database connection variables if not using Docker:
   ```env
   DB_USER=
   DB_PASSWORD=
   DB_HOST=
   DB_PORT=
   DB_NAME=
   ```
4. Alternatively, use Docker Compose to run both the PostgreSQL database and the ETL service.

## How to Run

### Run Locally

```sh
python crypto_etl.py
```

### Run with Docker Compose

```sh
docker compose up --build
```

The ETL script will fetch data for the defined coins and append it to the `crypto_market` table in PostgreSQL.
