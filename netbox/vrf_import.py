"""Module to resolve NetBox object IDs via slugs and push the VRF payload."""

import logging
import pynetbox

logger = logging.getLogger(__name__)


class VRFImporter:
    """Handles communication with the NetBox API for VRF synchronization."""

    def __init__(self, url: str, token: str) -> None:
        """Initialize the pynetbox API client."""
        self.nb = pynetbox.api(url, token=token)

    def push_vrf(self, vrf_name: str, static_config: dict) -> None:
        """Resolve NetBox IDs using slugs and create or update a VRF.

        Args:
            vrf_name (str): The name of the VRF collected from the device.
            static_config (dict): The dictionary from mapping.yaml containing 'tenant'.
        """
        logger.info("Processing VRF %s for NetBox synchronization...", vrf_name)

        try:
            # 1. Resolve Tenant ID using slug from static_config (homogeneously with Device)
            tenant_obj = self.nb.tenancy.tenants.get(slug=static_config.get("tenant"))
            if not tenant_obj:
                logger.error("Tenant with slug '%s' not found in NetBox.", static_config.get("tenant"))
                return

            # 2. Construct payload
            payload = {
                "name": vrf_name,
                "tenant": tenant_obj.id,
                # "rd": None, # Add RD here if your logic requires it
            }

            # 3. Upsert (Create or Update) the VRF
            existing_vrf = self.nb.ipam.vrfs.get(name=vrf_name)
            if existing_vrf:
                existing_vrf.update(payload)
                logger.info("Successfully updated VRF '%s' in NetBox.", vrf_name)
            else:
                self.nb.ipam.vrfs.create(payload)
                logger.info("Successfully created VRF '%s' in NetBox.", vrf_name)

        except Exception as error:
            logger.error("An error occurred while pushing VRF to NetBox: %s", error)