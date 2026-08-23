"""Module defining the Device class for merging configuration and live facts."""

import logging
from network.connection import connect
from network.commands import get_version
from utils.validator import load_device_config

logger = logging.getLogger(__name__)


class Device:
    """Represents a network device, combining static YAML attributes and live facts."""

    def __init__(self, mapping_file: str = "mapping.yaml") -> None:
        """Initialize the device by loading static attributes from the YAML file.

        Args:
            mapping_file (str): Path to the YAML configuration file.
        """
        # Load static configuration from YAML
        self.static_config = load_device_config(mapping_file)
        
        # Initialize dynamic attributes
        self.hostname = None
        self.version = None
        self.raw_version_output = None

    def collect_facts(self, connection_params: dict) -> None:
        """Connect to the device via Netmiko and retrieve live facts using Genie.

        Args:
            connection_params (dict): Connection parameters for Netmiko.
        """
        try:
            with connect(connection_params) as connection:
                self.raw_version_output = get_version(connection)
                
                # Extract specific fields from Genie output
                self.hostname = self.raw_version_output["version"]["hostname"]
                self.version = self.raw_version_output["version"]["version"]
                
                logger.info("Successfully collected live facts for device: %s", self.hostname)

        except Exception as error:
            logger.error("Failed to collect live facts: %s", error)
            raise

    def to_netbox_payload(self) -> dict:
        """Merge static YAML properties and live facts into a single dictionary.

        Returns:
            dict: Complete device payload for NetBox API.
        """
        return {
            "name": self.hostname,
            "version": self.version,
            "tenant": self.static_config.get("tenant"),
            "device_role": self.static_config.get("device_role"),
            "platform": self.static_config.get("platform"),
            "device_type": self.static_config.get("device_type"),
            "site": self.static_config.get("site"),
            "location": self.static_config.get("location"),
        }