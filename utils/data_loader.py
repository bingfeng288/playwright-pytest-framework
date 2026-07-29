"""
Data-driven testing utilities.
Loads test data from YAML/JSON files for parameterized tests.
"""
import os
import yaml
from typing import Any, Dict, List
from utils.logger import logger

DATA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "config", "test_data"
)


def load_yaml(filename: str) -> Dict[str, Any]:
    """Load a YAML data file from the test_data directory."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Test data file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    logger.debug(f"Loaded test data: {filename} ({len(data)} top-level keys)")
    return data


def get_login_data(category: str) -> List[Dict]:
    """Get login test data by category (valid_login / invalid_login)."""
    data = load_yaml("login_data.yaml")
    return data.get(category, [])


def get_api_data() -> Dict[str, Any]:
    """Get all API test data."""
    return load_yaml("api_data.yaml")


def parametrize_ids(data_list: List[Dict], key: str = "description") -> List[str]:
    """Generate readable test IDs from data-driven parameters."""
    return [item.get(key, f"case_{i}") for i, item in enumerate(data_list)]
