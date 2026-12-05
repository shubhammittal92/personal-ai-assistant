from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")



def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url , timeout=5)
    return response.text




#tools = [{} , {} , {}]


TOOLS =[
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns the current time in a human-readable format.",
            "parameters": {
                "type": "object",
                "properties": {},
            }
        }
    },


    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Returns the current weather information for a given city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city for which to get weather information."
                    }
                },
                "required": ["city"]
            }
        }
    }
]


FUNCTION_NAME_TO_FUNCTION_MAP = {

"get_current_time": get_current_time,
"get_city_weather": get_city_weather

}