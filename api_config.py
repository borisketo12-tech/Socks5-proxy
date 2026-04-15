import json

def get_api_config():
    ip = input('Enter the API IP address: ')
    port = input('Enter the API port number: ')
    config = {
        'url': f'http://{ip}:{port}/api',
        'ip': ip,
        'port': port
    }
    return config

if __name__ == '__main__':
    api_config = get_api_config()
    print(json.dumps(api_config, indent=4))