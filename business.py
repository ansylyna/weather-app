import os
import requests
import json
from datalayer import get_from_redis, save_to_redis
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(city):
    city = city.strip().lower()
    
    # 1. Check Redis
    cached = get_from_redis(f"forecast:{city}")
    if cached:
        print(f"🔥 Cache Hit for forecast: {city}")
        return json.loads(cached)

    # 2. API Call (Switching to 'forecast.json' and adding days=5)
    print(f"☁️ Cache Miss. Fetching 5-day forecast for: {city}")
    url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=5"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code != 200:
            return None

        # 3. Format Current + Forecast
        forecast_list = []
        for day in data["forecast"]["forecastday"]:
            forecast_list.append({
                "date": day["date"],
                "max_temp": day["day"]["maxtemp_c"],
                "min_temp": day["day"]["mintemp_c"],
                "condition": day["day"]["condition"]["text"],
                "icon": day["day"]["condition"]["icon"]
            })

        result = {
            "city": data["location"]["name"],
            "current_temp": data["current"]["temp_c"],
            "current_cond": data["current"]["condition"]["text"],
            "forecast": forecast_list
        }

        # 4. Save to Redis
        save_to_redis(f"forecast:{city}", json.dumps(result))
        return result
        
    except Exception as e:
        print(f"Error: {e}")
        return None
