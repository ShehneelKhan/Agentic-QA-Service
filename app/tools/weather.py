from app.schemas import ToolResponse, ToolSource


WEATHER_DATA = {
    "karachi": "Sunny, 32°C",
    "london": "Rainy, 12°C",
    "new york": "Cloudy, 10°C"
}


async def get_weather(city: str):

    weather = WEATHER_DATA.get(city.lower(), "Weather unavailable")

    return ToolResponse(
        result=f"The weather in {city} is {weather}.",
        source=ToolSource(
            name="WeatherService",
            url="internal"
        )
    ).dict()