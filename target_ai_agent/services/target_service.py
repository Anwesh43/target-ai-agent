from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 

load_dotenv()

class TargetService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"], timeout=4)
        self.apiKey = os.environ["SERP_API_KEY"]
        self.productsTcinMap = {

        }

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
            mapKey = "tcin"
            results = []
            if mainKey in response:
                for organicResult in response[mainKey]:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    if mapKey in organicResult:
                        self.productsTcinMap[organicResult[mapKey]] = organicResult 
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
            self._handleError(str(e))
            print("Fetcing from cached products")
            if productTcin in self.productsTcinMap:
                return self.productsTcinMap[productTcin]
            return self._handleError(f"{productTcin} is not present in cached products")