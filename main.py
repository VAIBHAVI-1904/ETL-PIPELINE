import argparse
import logging
import sys

from etl.db import get_engine
from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_incremental

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("pipeline.log"),
    ],
)

logger = logging.getLogger(__name__)

DEFAULT_SOURCE = "data/sales_raw.csv"


def run_pipeline(source: str) -> None:
    logger.info("========== Pipeline started ==========")
    logger.info("Source: %s", source)

    engine = get_engine()

    raw_df = extract_data(source)
    transformed_df = transform_data(raw_df)
    rows_loaded = load_incremental(transformed_df, engine)

    logger.info("========== Pipeline complete — %d row(s) loaded ==========", rows_loaded)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the sales ETL pipeline.")
    parser.add_argument(
        "--source",
        default=DEFAULT_SOURCE,
        help=f"Path to raw CSV file (default: {DEFAULT_SOURCE})",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        run_pipeline(args.source)
    except Exception as e:
        logger.critical("Pipeline failed: %s", e, exc_info=True)
        sys.exit(1)
