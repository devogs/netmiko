"""Module containing device commands executed via Netmiko with Genie parsing."""


def get_version(connection):
    """Retrieve parsed show version output."""
    return connection.send_command(
        "show version",
        use_genie=True,
    )


def get_vrf_list(connection):
    """Retrieve parsed show vrf output."""
    return connection.send_command(
        "show vrf",
        use_genie=True,
    )


def get_interface_brief(connection):
    """Retrieve parsed show ip interface brief output."""
    return connection.send_command(
        "show ip int brief",
        use_genie=True,
    )


def get_interfaces(connection):
    """Retrieve detailed parsed show interfaces output."""
    return connection.send_command(
        "show interfaces",
        use_genie=True,
    )


def get_interface_status(connection):
    """Retrieve parsed show interface status output."""
    return connection.send_command(
        "show interface status",
        use_genie=True,
    )