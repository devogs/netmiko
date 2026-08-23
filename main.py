"""Main orchestration script for network device integration into NetBox."""

import logging
from utils.device import Device
from utils.vrf import VRFCollector
from utils.config import get_network_config, get_netbox_config
from netbox.device_import import NetBoxImporter
from netbox.vrf_import import VRFImporter
from network.connection import connect

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def collect_and_push_device_data(device: Device, connection_params: dict, netbox_env: dict) -> None:
    """Collect device data and push it to NetBox."""
    try:
        netbox_client = NetBoxImporter(url=netbox_env["url"], token=netbox_env["token"])
        device.collect_facts(connection_params)
        netbox_client.push_device(device.to_netbox_payload())
    except Exception as error:
        logger.error("An error occurred during device data collection and push: %s", error)
        raise

def collect_and_push_vrf_data(device: Device, connection_params: dict, netbox_env: dict) -> None:
    """Collect VRF data and push it to NetBox."""
    try:
        vrf_importer = VRFImporter(url=netbox_env["url"], token=netbox_env["token"])
        vrf_collector = VRFCollector()
        
        with connect(connection_params) as connection:
            vrf_collector.collect_facts(connection)
            
        for vrf_name in vrf_collector.vrfs:
            vrf_importer.push_vrf(vrf_name, device.static_config)
    except Exception as error:
        logger.error("An error occurred during VRF data collection and push: %s", error)
        raise

def main() -> None:
    """Main entry point for the script."""
    logger.info("Starting synchronization...")
    try:
        netbox_env = get_netbox_config()
        connection_params = get_network_config()
        device = Device(mapping_file="mapping.yaml")
        
        # Sync Device first
        collect_and_push_device_data(device, connection_params, netbox_env)
        
        # Sync VRFs second
        collect_and_push_vrf_data(device, connection_params, netbox_env)
        
    except Exception as error:
        logger.error("Orchestration failed: %s", error)
    logger.info("Synchronization completed.")

if __name__ == "__main__":
    main()