import re
from weather_mcp import _get_weather_impl as get_weather

def extract_city(question: str, default="Hyderabad") -> str:
    m = re.findall(r"in\s+([A-Za-z][A-Za-z\s\-]+)", question, flags=re.IGNORECASE)
    city = m[-1].strip() if m else default

    for bad in ["today", "tomorrow", "weather"]:
        city = city.replace(bad, "").strip()

    return city

def answer(question: str) -> str:
    city = extract_city(question)
    wx = get_weather(city=city, mock=False)
    return f"According to the weather API, it's {wx} in {city}."

if __name__ == "__main__":
    q = input("You: ")
    print("AI:", answer(q))
