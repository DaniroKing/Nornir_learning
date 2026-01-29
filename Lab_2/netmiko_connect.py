from netmiko import ConnectHandler
import json

def connect_with_netmiko():
    with open('devices.json') as f:
        devices = json.load(f)['devices']
    
    for device in devices:
        try:
            connection = ConnectHandler(**device)
            connection.enable()
            
            output = connection.send_command('show ip interface brief')
            print(f"Output from {device['host']}:\n{output}")
            
            connection.disconnect()
            
        except Exception as e:
            print(f"Error connecting to {device['host']}: {str(e)}")

if __name__ == "__main__":
    connect_with_netmiko()