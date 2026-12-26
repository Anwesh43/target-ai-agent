from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 

load_dotenv()

class TargetService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "error",
            "message": message 
        }

    def searchProducts(self, query : str, sort : str = 'relevance'):
        try:
            qpParams = {
                "q": query, 
                "api_key": self.apiKey, 
                "engine": "target",
                "sort": sort 
            }
            response = self.client.getCall(endpoint = "search", qpParams = qpParams)
            keys = ["tcin", "price", "title", "rating", "reviews"]
            mainKey = "organic_results"
            results = []
            if mainKey in response:
                for organicResult in response[mainKey]:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getProductDetails(self, productTcin: str):
        try:
            qpParams = {
                "api_key": self.apiKey,
                "engine": "target_product",
                "tcin": productTcin
            }
            response = self.client.getCall(endpoint = "search", qpParams = qpParams)
            mainKey = "product_results"
            results = {}
            if mainKey in response:
                return response[mainKey]
            return results 
        except Exception as e:
            return self._handleError(str(e))