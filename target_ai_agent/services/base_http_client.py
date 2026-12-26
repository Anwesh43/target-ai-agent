import requests 
from typing import Dict 
from urllib.parse import urlencode 

class BaseHTTPClient:
    def __init__(self, baseURL : str, timeout : int = 10):
        self.baseURL = baseURL
        self.timeout = timeout 

    def getCall(self, endpoint : str, qpParams : Dict = {}):
        response = requests.get(f"{self.baseURL}/{endpoint}?{urlencode(qpParams)}", timeout = self.timeout)
        response.raise_for_status()
        return response.json()
    