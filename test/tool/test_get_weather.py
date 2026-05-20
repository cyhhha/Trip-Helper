from src.tool.get_weather import get_weather

def test_get_weather_success():
    result = get_weather("福州")
    print(result)
