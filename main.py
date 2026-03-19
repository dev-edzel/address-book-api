from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "initial"} 

"""
{
  "id": 1,
  "label": "Home",
  "street": "123 Sample St",
  "city": "Quezon City",
  "state": "Metro Manila",
  "postal_code": "1100",
  "country": "Philippines",
  "latitude": 14.6760,
  "longitude": 121.0437
}

"""
