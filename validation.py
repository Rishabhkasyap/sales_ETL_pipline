from logger import logger
import pandas as pd


def validate_nulls(df):
    null_count = df.isnull().sum().sum()  # .sum().sum() collapses Series to scalar
    if null_count > 0:
        logger.warning(f"Data contains {null_count} null values.")
    else:
        logger.info("No null values found in the data.")


def validate_duplicates(df):
    duplicate_count = df.duplicated().sum()
    if duplicate_count > 0:
        logger.warning(f"Data contains {duplicate_count} duplicate rows.")
    else:
        logger.info("No duplicate rows found in the data.")


def validate_revenue(df):
    negative_revenue = df[df["revenue"] < 0]
    if len(negative_revenue) > 0:
        logger.warning(f"Data contains {len(negative_revenue)} negative revenue values.")
    else:
        logger.info("No negative revenue values found in the data.")


def validate_dates(df):
    invalid = df[df["sale_date"] > pd.Timestamp.now()]
    if len(invalid) > 0:
        logger.warning(f"Data contains {len(invalid)} future sale_date values.")
    else:
        logger.info("No invalid sale_date values found in the data.")


def validate_row_count(df):
    count = len(df)
    logger.info(f"Merged row count: {count}")
    if count == 0:
        logger.error("No rows left after transformation.")


def validate_product_ids(df):
    # After merging, any unmatched product_ids are already dropped.
    # This checks for nulls in product_id as a proxy for bad joins.
    invalid = df[df["product_id"].isnull()]
    if len(invalid) > 0:
        logger.warning(f"Data contains {len(invalid)} rows with missing product_id.")
    else:
        logger.info("All product_id values are valid.")