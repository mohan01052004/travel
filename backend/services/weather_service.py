"""
Weather service for fetching real weather data.
"""
import os
import httpx
from typing import Dict, Any, Optional
from dotenv import load_dotenv

load_dotenv()

# OpenWeatherMap API (free tier available)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
WEATHER_API_URL = "http://api.openweathermap.org/data/2.5/weather"


async def get_weather_by_city(city_name: str) -> Optional[Dict[str, Any]]:
    """
    Get weather information for a city.
    Tries OpenWeatherMap API first, falls back to wttr.in (free, no API key).
    
    Args:
        city_name: Name of the city
        
    Returns:
        Dictionary with weather information or None if error
    """
    # Try OpenWeatherMap if API key is available
    if WEATHER_API_KEY:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                params = {
                    "q": city_name,
                    "appid": WEATHER_API_KEY,
                    "units": "metric"
                }
                
                response = await client.get(WEATHER_API_URL, params=params)
                
                if response.status_code == 200:
                    data = response.json()
                    return format_weather_response(data, city_name)
        except Exception as e:
            print(f"OpenWeatherMap API error: {e}")
    
    # Fallback to wttr.in (free, no API key required)
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # wttr.in is a free weather service, no API key needed
            url = f"https://wttr.in/{city_name}?format=j1"
            headers = {
                "User-Agent": "TravelAgentApp/1.0"
            }
            
            response = await client.get(url, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                return format_wttr_response(data, city_name)
    except Exception as e:
        print(f"wttr.in API error: {e}")
    
    # Final fallback to mock data
    return get_mock_weather(city_name)


def format_wttr_response(data: Dict[str, Any], city_name: str) -> Dict[str, Any]:
    """Format wttr.in API response."""
    try:
        current = data.get("current_condition", [{}])[0]
        temp_c = current.get("temp_C", "N/A")
        feels_like = current.get("FeelsLikeC", "N/A")
        humidity = current.get("humidity", "N/A")
        condition = current.get("weatherDesc", [{}])[0].get("value", "N/A")
        wind_speed_kmph = current.get("windspeedKmph", "N/A")
        pressure = current.get("pressure", "N/A")
        visibility = current.get("visibility", "N/A")
        
        return {
            "location": city_name,
            "temperature": f"{temp_c}°C",
            "feels_like": f"{feels_like}°C",
            "condition": condition,
            "humidity": f"{humidity}%",
            "wind_speed": f"{wind_speed_kmph} km/h",
            "pressure": f"{pressure} mb",
            "visibility": f"{visibility} km",
            "source": "wttr.in (Free)"
        }
    except Exception:
        return get_mock_weather(city_name)


def format_weather_response(data: Dict[str, Any], city_name: str) -> Dict[str, Any]:
    """Format OpenWeatherMap API response."""
    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})
    
    return {
        "location": city_name,
        "temperature": f"{main.get('temp', 'N/A')}°C",
        "feels_like": f"{main.get('feels_like', 'N/A')}°C",
        "condition": weather.get("description", "N/A").title(),
        "humidity": f"{main.get('humidity', 'N/A')}%",
        "wind_speed": f"{wind.get('speed', 'N/A') * 3.6:.1f} km/h",  # Convert m/s to km/h
        "pressure": f"{main.get('pressure', 'N/A')} hPa",
        "visibility": f"{data.get('visibility', 0) / 1000:.1f} km" if data.get('visibility') else "N/A",
        "icon": weather.get("icon", ""),
        "source": "OpenWeatherMap"
    }


def get_mock_weather(city_name: str) -> Dict[str, Any]:
    """Return mock weather data when API is unavailable."""
    return {
        "location": city_name,
        "temperature": "25°C",
        "feels_like": "27°C",
        "condition": "Partly Cloudy",
        "humidity": "65%",
        "wind_speed": "10 km/h",
        "pressure": "1013 hPa",
        "visibility": "10 km",
        "note": "Using mock data. Set WEATHER_API_KEY in .env file for real weather data.",
        "source": "Mock"
    }

