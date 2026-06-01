# extract data
import requests
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

COINS = ["btc-bitcoin", "eth-ethereum", "shx-stronghold-token", "adx-adex", "ltai-libertai", "dogei-dogei"]

for coin_id in COINS:

    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}?quotes=USD"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        df = pd.json_normalize(data)
        df = df[['id', 'name', 'symbol', 'total_supply', 'quotes.USD.price', 'quotes.USD.percent_change_24h', 'quotes.USD.ath_price', 'quotes.USD.ath_date' ]]
        
        # retrieve env variables
        DB_USER = os.getenv('DB_USER')
        DB_PASSWORD = os.getenv('DB_PASSWORD')
        DB_HOST = os.getenv('DB_HOST')
        DB_PORT = os.getenv('DB_PORT')
        DB_NAME = os.getenv('DB_NAME')

        engine = create_engine(f'postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

        df.to_sql('crypto_market', con=engine, if_exists='append', index=False)
        print(df)
    else:
        print(f"Pipeline failed with Status code: {response.status_code}" )
