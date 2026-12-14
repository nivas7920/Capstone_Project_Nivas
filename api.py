import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import CountryDatabaseManager

app = FastAPI(title="Country Data API")
db = CountryDatabaseManager()


class CountryCreate(BaseModel):
    country_name: str
    capital: str
    population: int
    area: float


class CountryUpdate(BaseModel):
    capital: str
    population: int
    area: float


@app.get("/countries")
def get_countries():
    return db.get_all_countries()


@app.get("/countries/{country_name}")
def get_country(country_name: str):
    country = db.get_country(country_name)
    if country is None:
        raise HTTPException(status_code=404, detail="Country not found")
    return country


@app.post("/countries", status_code=201)
def create_country(country: CountryCreate):
    try:
        db.create_country(country.model_dump())
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Country already exists")
    return {"message": "Country created successfully"}


@app.put("/countries/{country_name}")
def update_country(country_name: str, country: CountryUpdate):
    if not db.update_country(country_name, country.capital, country.population, country.area):
        raise HTTPException(status_code=404, detail="Country not found")
    return {"message": "Country updated successfully"}


@app.delete("/countries/{country_name}")
def delete_country(country_name: str):
    if not db.delete_country(country_name):
        raise HTTPException(status_code=404, detail="Country not found")
    return {"message": "Country deleted successfully"}
