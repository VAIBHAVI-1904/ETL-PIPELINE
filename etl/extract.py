import logging
import pandas as pd

logger = logging.getLogger(__name__)


def extract_data(file_path: str) -> pd.DataFrame:
    """
    Read raw sales data from a CSV file.

    Args:
        file_path: Path to the source CSV file.

    Returns:
        DataFrame containing the raw data.

    Raises:
        FileNotFoundError: If the CSV file does not exist.
        Exception: For any other read errors.
    """
    try:
        df = pd.read_csv(file_path)
        logger.info("Extracted %d rows from '%s'.", len(df), file_path)
        return df
    except FileNotFoundError:
        logger.error("Source file not found: %s", file_path)
        raise
    except Exception as e:
        logger.error("Extraction failed: %s", e)
        raise
