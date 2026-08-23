"""Module to load organization and device defaults from a YAML file."""

import logging
import os
import yaml

logger = logging.getLogger(__name__)

DEFAULT_CONFIG_FILE = "mapping.yaml"


def load_device_config(file_path: str = DEFAULT_CONFIG_FILE) -> dict:
    """Load the device configuration and organization data from a YAML file.

    Args:
        file_path (str): Path to the YAML configuration file.

    Returns:
        dict: Dictionary containing tenant, device_role, platform, device_type, site, and location.
    """
    if not os.path.exists(file_path):
        logger.error("Configuration file not found at: %s", file_path)
        raise FileNotFoundError(f"Configuration file not found: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as file_handle:
            config_data = yaml.safe_load(file_handle)
            logger.info("Successfully loaded configuration from %s", file_path)
            return config_data or {}
    except yaml.YAMLError as error:
        logger.error("Error parsing YAML file: %s", error)
        raise