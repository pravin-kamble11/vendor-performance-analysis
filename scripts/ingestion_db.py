import pandas as pd
import os
from sqlalchemy import create_engine
import gc
import logging
import time

# Create logs folder if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Logging configuration
logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# Database connection
engine = create_engine('sqlite:///inventory.db')


def ingest_db(file_path, table_name, engine):
    '''This function ingests CSV data into database tables'''

    first_chunk = True

    for chunk in pd.read_csv(file_path, chunksize=100000):

        chunk.to_sql(
            name=table_name,
            con=engine,
            if_exists='replace' if first_chunk else 'append',
            index=False,
            chunksize=10000
        )

        first_chunk = False

        print(f"Inserted {len(chunk):,} rows into {table_name}")

    print(f"{table_name} uploaded successfully!")


def load_raw_data():
    '''This function loads CSV files and ingests them into the database'''

    start = time.time()

    for file in os.listdir('data'):

        if file.lower().endswith('.csv'):

            file_path = os.path.join('data', file)
            table_name = os.path.splitext(file)[0]

            print(f"\nUploading: {file}")

            logging.info(f'Ingesting {file} into database')

            ingest_db(file_path, table_name, engine)

            gc.collect()

    end = time.time()

    total_time = (end - start) / 60

    logging.info('Ingestion Complete')
    logging.info('----------Ingestion Complete----------')
    logging.info(f'Total Time Taken: {total_time:.2f} minutes')

    print(f"\nAll files uploaded successfully!")
    print(f"Total time taken: {total_time:.2f} minutes")


if __name__ == "__main__":
    load_raw_data()