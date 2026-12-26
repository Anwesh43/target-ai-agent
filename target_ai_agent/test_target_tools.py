from tools.target_tools import searchProducts, getProductDetails, getSortByTypes
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__":
    productsCoffee = searchProducts("coffee", "newest")
    writeFile("test_search.json", productsCoffee)
    writeFile("test_types.json", getSortByTypes())
    if len(productsCoffee) > 0:
        writeFile("test_product_coffee.json", getProductDetails(productsCoffee[0]["tcin"]))
