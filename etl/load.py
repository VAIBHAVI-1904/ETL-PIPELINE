import logging
import pandas as pd
from sqlalchemy import Engine, text

logger = logging.getLogger(__name__)

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS sales (
    order_id    INT PRIMARY KEY,
    customer_id INT,
    product     TEXT,
    quantity    INT,
    price       FLOAT,
    order_date  DATE,
    revenue     FLOAT
);
"""


def ensure_table(engine: Engine) -> None:
    """Create the sales table if it does not already exist."""
    with engine.connect() as conn:
        conn.execute(text(CREATE_TABLE_SQL))
        conn.commit()
    logger.info("Sales table verified / created.")


def load_incremental(df: pd.DataFrame, engine: Engine) -> int:
    """
    Append only rows newer than the latest order_date already in the database.

    Uses a watermark strategy: reads MAX(order_date) from the sales table,
    then inserts only records with order_date strictly greater than that value.

    Args:
        df:     Transformed DataFrame.
        engine: Active SQLAlchemy engine.

    Returns:
        Number of rows inserted (0 if nothing new).

    Raises:
        Exception: On any database error.
    """
    try:
        ensure_table(engine)

        with engine.connect() as conn:
            result = conn.execute(text("SELECT MAX(order_date) FROM sales;"))
            max_date = result.fetchone()[0]

        if max_date:
            logger.info("Watermark — last loaded date: %s", max_date)
            new_rows = df[df["order_date"] > pd.to_datetime(max_date)]
        else:
            logger.info("Table is empty — loading all rows.")
            new_rows = df

        if new_rows.empty:
            logger.info("No new records to load.")
            return 0

        new_rows.to_sql(
            name="sales",
            con=engine,
            if_exists="append",
            index=False,
            method="multi",
        )
        logger.info("Inserted %d new row(s) into sales.", len(new_rows))
        return len(new_rows)

    except Exception as e:
        logger.error("Load failed: %s", e)
        raise
