from typing import Optional
from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/ip/{ip}")
async def get_ip(ip: str):
    
   
    try:
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url)
        data = response.json()
        return {
            "lat": data.get("lat"),
            "lon": data.get("lon")
        }   
        
    except Exception as e:
        return {"Error": str(e)}

