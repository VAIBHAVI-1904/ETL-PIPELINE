import os
import logging
from sqlalchemy import create_engine, Engine
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


def get_engine() -> Engine:
    """
    Build a SQLAlchemy engine from environment variables.

    Required env vars (set in .env):
        DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME

    Returns:
        Connected SQLAlchemy Engine.

    Raises:
        EnvironmentError: If any required variable is missing.
    """
    required = ["DB_USER", "DB_PASSWORD", "DB_HOST", "DB_PORT", "DB_NAME"]
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variables: {missing}. "
            "Copy .env.example to .env and fill in your values."
        )

    url = (
        f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )
    engine = create_engine(url)
    logger.info("Database engine created (host=%s, db=%s).", os.getenv("DB_HOST"), os.getenv("DB_NAME"))
    return engine
