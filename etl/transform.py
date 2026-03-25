import logging
import pandas as pd

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = {"order_id", "customer_id", "product", "quantity", "price", "order_date"}


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and enrich raw sales data.

    Steps:
        1. Validate that all required columns are present.
        2. Drop duplicate rows.
        3. Drop rows with any null values.
        4. Parse order_date as a proper datetime.
        5. Compute revenue = quantity * price.

    Args:
        df: Raw DataFrame from the extract step.

    Returns:
        Cleaned and enriched DataFrame.

    Raises:
        ValueError: If required columns are missing.
        Exception: For any other transformation errors.
    """
    try:
        missing = REQUIRED_COLUMNS - set(df.columns)
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        before = len(df)
        df = df.drop_duplicates()
        df = df.dropna(subset=list(REQUIRED_COLUMNS))
        dropped = before - len(df)
        if dropped:
            logger.warning("Dropped %d duplicate/null rows.", dropped)

        df["order_date"] = pd.to_datetime(df["order_date"])
        df["revenue"] = df["quantity"] * df["price"]

        logger.info("Transformation complete. %d rows ready to load.", len(df))
        return df
    except ValueError:
        raise
    except Exception as e:
        logger.error("Transformation failed: %s", e)
        raise
