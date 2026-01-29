from scrapli import Scrapli
import json

def connect_with_scrapli():
    with open('devices.json') as f:
        devices = json.load(f)['devices']
    
    for device_config in devices:
        try:
            # Создаем конфигурацию для Scrapli
            scrapli_device = {
                "host": device_config["host"],
                "auth_username": device_config["username"],
                "auth_password": device_config["password"],
                "auth_secondary": device_config["secret"],
                "auth_strict_key": False,
                "platform": "cisco_iosxe",
                "transport": "system"  # Используем системный SSH
            }
            
            # Создаем соединение
            conn = Scrapli(**scrapli_device)
            conn.open()
            
            # Отправляем команду
            response = conn.send_command("show version")
            print(f"=== Device: {device_config['host']} ===")
            print(f"Success: {response.result}\n")
            
            # Получаем конфигурацию
            config_response = conn.send_command("show running-config")
            print(f"Running config (first 500 chars): {config_response.result[:500]}...\n")
            
            conn.close()
            
        except Exception as e:
            print(f"Error connecting to {device_config['host']}: {str(e)}")

if __name__ == "__main__":
    connect_with_scrapli()