import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city: str):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "pt_br"
    }

    response = requests.get(BASE_URL, params=params)

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("Erro:", response.json())
        return

    data = response.json()
    print(data)

if __name__ == "__main__":
    city = input("Digite a cidade: ")
    get_weather(city)
