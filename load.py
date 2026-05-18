from sqlalchemy import create_engine
from logger import logger
def load_data(df):

    try:
        logger.info("Starting data loading into the database.")


        engine = create_engine("mysql+pymysql://admin:password@localhost:3306/sales_etl_pipline")

        df.to_sql(
        name="sales_summary",
        con=engine,
        if_exists="replace",
        index=False
        )
        logger.info("Data loading completed successfully.")
        print("Data loaded successfully into the database.")
    except Exception as e:
        logger.error(f"Error during data loading: {e}")