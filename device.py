from netmiko import ConnectHandler
import dotenv
import os

dotenv.load_dotenv()
TYPE = os.getenv("TYPE")
HOST = os.getenv("HOST")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

switch = {
    'device_type': TYPE,
    'host': HOST,
    'username': USERNAME,
    'password': PASSWORD
}

try:
    with ConnectHandler(**switch) as net_conn:
        output = net_conn.send_command('show ip int brief', use_genie=True)
        print(output)
except Exception as e:
    print(f"An error occurred: {e}")