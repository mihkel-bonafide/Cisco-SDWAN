import requests
from hostfile import vmanage_controller, login_endpoint, username, pword, base_uri   
from urllib3.exceptions import InsecureRequestWarning 
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

""" 
This will pull a list of all devices connected to the target SD-WAN vManage controller. 
Connection details are imported from hostfile.py.
"""

def get_token():
    url = vmanage_controller + login_endpoint
    payload = {'j_username': username, 'j_password': pword}
    session = requests.session()
    response = session.post(url, data=payload, verify=False)
    
    if response.status_code == 200 and 'JSESSIONID' in session.cookies:
        print("Authentication successful.")
        return session.cookies['JSESSIONID']
    else:
        print("Authentication failed.")
        return None

def get_devices(token):
    endpoint = "system/device/vedges"
    url = base_uri + endpoint
    headers = {'Cookie': f'JSESSIONID={token}'}
    response = requests.get(url, headers=headers, verify=False)
    
    if response.status_code == 200:
        devices = response.json().get('data', [])
        print("Devices retrieved successfully.")
        for device in devices:
            print(f"Device Model: {device.get('deviceModel')}, Serial #: {device.get('serialNumber')}, Device-State: {device.get('deviceState')}")
    else:
        print("Failed to retrieve devices.")

def main():
    token = get_token()
    if token:
        get_devices(token)
    else:
        print("You failed to obtain session token, sucker! Bush league.")   


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass  