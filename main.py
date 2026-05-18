from extract import extract_data
from transform import transform_data
from load import load_data
from logger import logger
def run_etl_pipeline():
    try:
        logger.info("ETL pipeline started.")
        customers, products, sales = extract_data()
        transformed_data = transform_data(
        customers,
        products,
        sales
        )
        load_data(transformed_data)
        logger.info("ETL pipeline completed successfully.")
    except Exception as e:
        logger.error(f"ETL pipeline failed: {e}")

if __name__ == "__main__":
    run_etl_pipeline()
