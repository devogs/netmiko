from netmiko import ConnectHandler


def connect(device):
    try:
        return ConnectHandler(**device)
    except Exception as e:
        print(f"Connection failed: {e}")
        return None