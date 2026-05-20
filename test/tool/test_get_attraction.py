from dotenv import load_dotenv

from src.tool.get_attraction import get_attraction

load_dotenv()


def test_get_attraction_success():
    city = "泉州"
    weather = "晴"
    result = get_attraction(city, weather)
    print(result)
