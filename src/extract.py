import requests
import json
import os

api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

url = "https://api.restcountries.com/countries/v5"

headers = {
    "Authorization": "Bearer " + api_key
}

countries = []
offset = 0
limit = 100

while True:

    response = requests.get(
        url + "?limit=" + str(limit) + "&offset=" + str(offset),
        headers=headers
    )

    data = response.json()

    page = data["data"]["objects"]

    countries.extend(page)

    if data["data"]["meta"]["more"] == False:
        break

    offset = offset + limit

with open("data/raw/countries_raw.json", "w", encoding="utf-8") as file:
    json.dump(countries, file, indent=4, ensure_ascii=False)

print("Data extraction successful!")
print("Number of countries:", len(countries))