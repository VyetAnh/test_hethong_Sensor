import requests

API_KEY = "YOUR_OPENWEATHER_API_KEY"
CITY = "Hanoi"

def get_weather_data():

    url = (
        f"https://api.openweathermap.org/data/2.5/forecast"
        f"?q={CITY}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url).json()

    item = response["list"][0]

    return {
        "rain_1h_mm": item.get("rain", {}).get("3h", 0),
        "rain_3h_mm": item.get("rain", {}).get("3h", 0),
        "rain_6h_mm": item.get("rain", {}).get("3h", 0),
        "rain_12h_mm": item.get("rain", {}).get("3h", 0),

        "forecast_temp_1h_c": item["main"]["temp"],
        "forecast_temp_3h_c": item["main"]["temp"],
        "forecast_temp_6h_c": item["main"]["temp"],
        "forecast_temp_12h_c": item["main"]["temp"]
    }
