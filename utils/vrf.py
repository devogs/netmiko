"""Module defining the VRF class for collecting VRF facts."""

import logging
from network.commands import get_vrf_list

logger = logging.getLogger(__name__)

class VRFCollector:
    """Represents collection of VRFs from a device."""

    def __init__(self) -> None:
        self.vrfs = []

    def collect_facts(self, connection) -> None:
        """Retrieve VRF facts using Genie."""
        try:
            raw_output = get_vrf_list(connection)
            # Genie parses 'show vrf' into a dictionary structure
            vrf_data = raw_output.get("vrf", {})
            self.vrfs = list(vrf_data.keys())
            logger.info("Successfully collected %d VRFs: %s", len(self.vrfs), self.vrfs)
        except Exception as error:
            logger.error("Failed to collect VRF facts: %s", error)
            raise
