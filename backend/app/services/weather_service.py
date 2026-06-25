def get_live_weather(city: str) -> dict:
    return {
        "city": city,
        "temperature_c": 32,
        "humidity": 70,
        "rainfall_mm": 12,
        "wind_speed": 10,
        "source": "demo-weather"
    }
