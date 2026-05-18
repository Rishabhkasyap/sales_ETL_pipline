import pandas as pd
from logger import logger
from validation import (
    validate_nulls,
    validate_duplicates,
    validate_revenue,
    validate_dates,
    validate_row_count,
    validate_product_ids,
)


def transform_data(customers, products, sales):
    try:
        logger.info("Starting data transformation.")

        # Validate raw inputs before merging
        for name, df in [("customers", customers), ("products", products), ("sales", sales)]:
            logger.info(f"Validating raw input: {name}")
            validate_nulls(df)
            validate_duplicates(df)

        # Merge sales with customers, then products
        logger.info(f"Sales rows before merge: {len(sales)}")
        merged_df = sales.merge(customers, on="customer_id", how="inner")
        logger.info(f"After customer merge: {len(merged_df)}")
        merged_df = merged_df.merge(products, on="product_id", how="inner")
        logger.info(f"After product merge: {len(merged_df)}")

        # Derived columns
        merged_df["revenue"] = merged_df["quantity"] * merged_df["price"]
        merged_df["sale_date"] = pd.to_datetime(merged_df["sale_date"])

        # Validate merged/derived data
        validate_revenue(merged_df)
        validate_dates(merged_df)
        validate_row_count(merged_df)
        validate_product_ids(merged_df)

        logger.info(f"Data transformation completed. Rows: {len(merged_df)}")
        return merged_df

    except Exception as e:
        logger.error(f"Error during data transformation: {e}")
        raise