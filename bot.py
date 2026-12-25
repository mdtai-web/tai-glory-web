import os
import time
import base64
import httpx
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# Environment Variables
BASE_URL = os.environ.get('BASE_URL', 'https://clientbp.ppmainecoonghj.com')
JWT_TOKEN = os.environ.get('JWT_TOKEN')
CLAN_ID = os.environ.get('CLAN_ID')
RELEASE_VERSION = os.environ.get('RELEASE_VERSION', 'OB56')
AES_KEY = os.environ.get('AES_KEY') # 16 bytes
AES_IV = os.environ.get('AES_IV') # 16 bytes

def make_request():
    client = httpx.Client(verify=False)
    # Headers structure from br_engine
    headers = {
        'Authorization': f'Bearer {JWT_TOKEN}',
        'Content-Type': 'application/x-www-form-urlencoded',
        'ReleaseVersion': RELEASE_VERSION,
        'X-GA-v1': '1',
        'X-GA-SV': str(int(time.time())),
        'X-Unity-Version': '2018.4.12f1',
        'User-Agent': 'UnityPlayer/2018.4.12f1'
    }
    
    # Simple payload example - in production encode with AES and PB
    payload = b'{"clan_id":' + CLAN_ID.encode() + b', "check": 1}'
    
    response = client.post(f"{BASE_URL}/RequestJoinClan", headers=headers, content=payload)
    print("Status:", response.status_code)
    print("Response:", response.text)

if __name__ == '__main__':
    make_request()
