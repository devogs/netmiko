"""Module responsible for parsing network interface facts using Genie."""

import logging

logger = logging.getLogger(__name__)


def get_device_interfaces(connection) -> dict:
    """Parse interface details and IP addresses using Genie.

    Args:
        connection: Active Netmiko/Genie connection object.

    Returns:
        dict: Parsed interface dictionary from Genie, or empty dict on failure.
    """
    try:
        interface_output = connection.parse("show ip interface brief")
        logger.info("Successfully parsed interface details via Genie.")
        return interface_output
    except Exception as error:
        logger.error("Failed to parse interfaces: %s", error)
        return {}