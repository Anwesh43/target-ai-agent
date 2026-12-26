from services.target_service import TargetService 

targetService = TargetService()

def searchProducts(query : str, sort : str = 'relevance'):
    print(f"Calling searchProducts tool for {query} and sorting by {sort}")
    return targetService.searchProducts(query = query, sort = sort)

def getProductDetails(productTcin : str):
    print(f"Calling getProductDetails tool for {productTcin}")
    return targetService.getProductDetails(productTcin=productTcin)

def getSortByTypes():
    print("Calling getSortByTypes tool")
    return [
        {
            "name": "relevance",
            "description": "Relevance (default)"
        },
        {
            "name": "featured",
            "description": "Featured"
        },
        {
            "name": "price_low",
            "description": "Price: low to high"
        },
        {
            "name": "price_high",
            "description": "Price: high to low"
        },
        {
            "name": "rating_high",
            "description": "Guest rating"
        },
        {
            "name": "best_seller",
            "description": "Bestselling"
        },
        {
            "name": "newest",
            "description": "Newest"
        }
    ]

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}, display user little bit of summary"
    }

def getTools():
    tools = []
    tools.append(getProductDetails)
    tools.append(searchProducts)
    tools.append(getSortByTypes)
    tools.append(writeHTML)
    return tools 