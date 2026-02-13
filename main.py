from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "alive"}

@app.get("/usdsek")
def usdsek():
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    try:
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()
        rate = data.get("rates", {}).get("SEK")
        if rate is None:
            return {"error": "Kunde inte hämta kursen"}
        return {"usdsek": rate}
    except Exception as e:
        return {"error": str(e)}

@app.get("/coffeeprice")
def coffeeprice():
    # Testdata – pris i USD per pund kaffe
    price_usd = 303.5
    return {"coffee_usd_per_pound": price_usd}