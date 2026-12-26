import asyncio 
import sys 
from agents.target_agent import analyseProducts 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    asyncio.run(analyseProducts(prompt = prompt))
