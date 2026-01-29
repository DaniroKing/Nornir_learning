import paramiko
import json
import time

def connect_with_paramiko():
    with open('devices.json') as f:
        devices = json.load(f)['devices']
    
    for device in devices:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        try:
            client.connect(
                hostname=device['host'],
                username=device['username'],
                password=device['password'],
                look_for_keys=False
            )
            
            # Переход в режим enable
            shell = client.invoke_shell()
            shell.send('enable\n')
            time.sleep(1)
            shell.send(f"{device['secret']}\n")
            time.sleep(1)
            
            # Выполнение команды
            shell.send('show version\n')
            time.sleep(2)
            
            # Чтение вывода
            output = shell.recv(65535).decode()
            print(f"Output from {device['host']}:\n{output}")
            
        except Exception as e:
            print(f"Error connecting to {device['host']}: {str(e)}")
        finally:
            client.close()

if __name__ == "__main__":
    connect_with_paramiko()