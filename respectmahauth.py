import requests
from hostfile import vmanage_controller, login_endpoint, username, pword    
from urllib3.exceptions import InsecureRequestWarning 
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

""" 
I'm authenticating against the SD-WAN vManage controller to obtain a session cookie for further API calls.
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


def main():
    token = get_token()
    if token:
        print(f"Here's yer damn shitcoin: {token}")
    else:
        print("You failed to obtain session token, sucker! Bush league.")


if __name__ == "__main__":
    main()


