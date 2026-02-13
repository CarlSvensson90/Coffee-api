from fastapi import FastAPI

app = FastAPI()

@app.get("/usdsek")
def usdsek():
    return {"usdsek": 11.05}

@app.get("/coffeeprice")
def coffeeprice():
    return {"coffee_usd_per_pound": 303.5}
