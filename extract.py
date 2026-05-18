import pandas as pd
from logger import logger

def extract_data():
    try:
        logger.info("Starting data extraction.")

        customers = pd.read_csv('data/customers.csv')
        products = pd.read_csv('data/products.csv')
        sales = pd.read_csv('data/sales.csv')
        logger.info("Data extraction completed successfully.")

        return customers, products, sales
    except Exception as e:
        logger.error(f"Error during data extraction: {e}")
        raise
