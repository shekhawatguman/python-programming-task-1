import requests

API_KEY = "YOUR_API_KEY"

def weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    data = requests.get(url).json()

    temp = data["main"]["temp"]

    desc = data["weather"][0]["description"]

    return temp, desc