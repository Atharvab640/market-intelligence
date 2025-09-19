# src/utils.py
import logging
import os

def setup_logging(log_file):
    """Set up logging configuration."""
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logging.info("Logging is set up.")

def ensure_directory_exists(directory):
    """Ensure that a directory exists, create it if it doesn't."""
    if not os.path.exists(directory):
        os.makedirs(directory)

def clean_text(text):
    """Clean text by removing special characters and extra spaces."""
    import re
    return re.sub(r'[^\w\s]', '', text).strip()

def save_dataframe_to_parquet(df, path):
    """Save a DataFrame to a Parquet file."""
    ensure_directory_exists(os.path.dirname(path))
    df.to_parquet(path, index=False)
