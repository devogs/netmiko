"""Module to load configuration from separate .env files."""

import os
from dotenv import load_dotenv


def get_network_config() -> dict:
    """Load network device credentials from .env.network.

    Returns:
        dict: Connection parameters for Netmiko.
    """
    # Load from the specific network .env file
    load_dotenv(".env.network")

    return {
        "device_type": os.getenv("NETWORK_DEVICE_TYPE", "cisco_ios"),
        "host": os.getenv("NETWORK_HOST"),
        "username": os.getenv("NETWORK_USERNAME"),
        "password": os.getenv("NETWORK_PASSWORD"),
    }


def get_netbox_config() -> dict:
    """Load NetBox API credentials from .env.netbox.

    Returns:
        dict: URL and Token for pynetbox.
    """
    # Load from the specific NetBox .env file
    load_dotenv(".env.netbox")

    return {
        "url": os.getenv("NETBOX_URL"),
        "token": os.getenv("NETBOX_TOKEN"),
    }