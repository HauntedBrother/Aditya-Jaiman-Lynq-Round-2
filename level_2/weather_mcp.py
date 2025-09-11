from fastmcp import FastMCP
import requests

OPENWEATHER_API_KEY = "XXX"

app = FastMCP("weather-mcp")

def _get_weather_impl(city: str, units: str = "metric", mock: bool = False) -> str:
    if mock or not OPENWEATHER_API_KEY:
        return f"cloudy with light rain, 27°C"

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": units}
    try:
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        desc = data["weather"][0]["description"]
        temp = round(float(data["main"]["temp"]))
        return f"{desc}, {temp}°C"
    except Exception as e:
        return f"(fallback) cloudy with light rain, 27°C (error: {e})"

@app.tool()
def get_weather(city: str, units: str = "metric", mock: bool = False) -> str:
    return _get_weather_impl(city, units, mock)

if __name__ == "__main__":
    app.run()
