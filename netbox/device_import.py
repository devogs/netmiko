"""Module to resolve NetBox object IDs via slugs and push the device payload."""

import logging
import pynetbox

logger = logging.getLogger(__name__)


class NetBoxImporter:
    """Handles communication with the NetBox API for synchronization."""

    def __init__(self, url: str, token: str) -> None:
        """Initialize the pynetbox API client.

        Args:
            url (str): The base URL of the NetBox instance.
            token (str): The API token for authentication.
        """
        self.nb = pynetbox.api(url, token=token)

    def push_device(self, device_data: dict) -> None:
        """Resolve NetBox IDs using slugs and create or update a device.

        Args:
            device_data (dict): The dictionary compiled from YAML and Genie facts.
        """
        hostname = device_data["name"]
        logger.info("Processing device %s for NetBox synchronization...", hostname)

        try:
            # 1. Resolve Site ID using slug
            site_obj = self.nb.dcim.sites.get(slug=device_data["site"])
            if not site_obj:
                logger.error("Site with slug '%s' not found in NetBox.", device_data["site"])
                return

            # 2. Resolve Tenant ID using slug
            tenant_obj = self.nb.tenancy.tenants.get(slug=device_data["tenant"])
            if not tenant_obj:
                logger.error("Tenant with slug '%s' not found in NetBox.", device_data["tenant"])
                return

            # 3. Resolve Device Role ID using slug
            role_obj = self.nb.dcim.device_roles.get(slug=device_data["device_role"])
            if not role_obj:
                logger.error("Device Role with slug '%s' not found in NetBox.", device_data["device_role"])
                return

            # 4. Resolve Device Type ID using model/slug
            type_obj = self.nb.dcim.device_types.get(slug=device_data["device_type"])
            if not type_obj:
                logger.error("Device Type with slug '%s' not found in NetBox.", device_data["device_type"])
                return

            # 5. Resolve Platform ID using slug
            platform_obj = self.nb.dcim.platforms.get(slug=device_data["platform"])
            if not platform_obj:
                logger.error("Platform with slug '%s' not found in NetBox.", device_data["platform"])
                return

            # 6. Resolve Location ID safely using slug and site constraint
            location_id = None
            if device_data.get("location"):
                location_obj = self.nb.dcim.locations.get(
                    site_id=site_obj.id, slug=device_data["location"]
                )
                if location_obj:
                    location_id = location_obj.id
                else:
                    logger.warning(
                        "Location with slug '%s' not found under site '%s'.",
                        device_data["location"],
                        device_data["site"],
                    )

            # 7. Construct payload using explicit numeric IDs for NetBox
            payload = {
                "name": hostname,
                "site": site_obj.id,
                "tenant": tenant_obj.id,
                "role": role_obj.id,
                "device_type": type_obj.id,
                "platform": platform_obj.id,
                "location": location_id,
                "status": "active",
            }

            # 8. Upsert (Create or Update) the device
            existing_device = self.nb.dcim.devices.get(name=hostname)
            if existing_device:
                existing_device.update(payload)
                logger.info("Successfully updated device '%s' in NetBox.", hostname)
            else:
                self.nb.dcim.devices.create(payload)
                logger.info("Successfully created device '%s' in NetBox.", hostname)

        except Exception as error:
            logger.error("An error occurred while pushing device to NetBox: %s", error)