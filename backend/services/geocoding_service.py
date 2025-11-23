"""
Geocoding service for location detection and GPS coordinates.
Uses OpenStreetMap Nominatim API (free, no API key required).
"""
import httpx
from typing import Dict, Any, Optional, Tuple
import time

# OpenStreetMap Nominatim API - FREE, no API key needed
NOMINATIM_API_URL = "https://nominatim.openstreetmap.org/search"


# Fallback GPS coordinates for common cities (works without API key)
CITY_COORDINATES = {
    "bangalore": (12.9716, 77.5946),
    "bengaluru": (12.9716, 77.5946),
    "banglore": (12.9716, 77.5946),
    "mumbai": (19.0760, 72.8777),
    "bombay": (19.0760, 72.8777),
    "delhi": (28.6139, 77.2090),
    "new delhi": (28.6139, 77.2090),
    "kolkata": (22.5726, 88.3639),
    "calcutta": (22.5726, 88.3639),
    "chennai": (13.0827, 80.2707),
    "madras": (13.0827, 80.2707),
    "hyderabad": (17.3850, 78.4867),
    "pune": (18.5204, 73.8567),
    "ahmedabad": (23.0225, 72.5714),
    "jaipur": (26.9124, 75.7873),
    "lucknow": (26.8467, 80.9462),
    "kanpur": (26.4499, 80.3319),
    "nagpur": (21.1458, 79.0882),
    "indore": (22.7196, 75.8577),
    "thane": (19.2183, 72.9781),
    "bhopal": (23.2599, 77.4126),
    "visakhapatnam": (17.6868, 83.2185),
    "patna": (25.5941, 85.1376),
    "vadodara": (22.3072, 73.1812),
    "ghaziabad": (28.6692, 77.4538),
    "ludhiana": (30.9010, 75.8573),
    "agra": (27.1767, 78.0081),
    "nashik": (19.9975, 73.7898),
    "faridabad": (28.4089, 77.3178),
    "meerut": (28.9845, 77.7064),
    "rajkot": (22.3039, 70.8022),
    "varanasi": (25.3176, 82.9739),
    "srinagar": (34.0837, 74.7973),
    "amritsar": (31.6340, 74.8723),
    "chandigarh": (30.7333, 76.7794),
    "kochi": (9.9312, 76.2673),
    "cochin": (9.9312, 76.2673),
    "thiruvananthapuram": (8.5241, 76.9366),
    "trivandrum": (8.5241, 76.9366),
    "mysore": (12.2958, 76.6394),
    "mysuru": (12.2958, 76.6394),
    "gurgaon": (28.4089, 77.0378),
    "gurugram": (28.4089, 77.0378),
}


async def get_coordinates(city_name: str) -> Optional[Tuple[float, float]]:
    """
    Get GPS coordinates (latitude, longitude) for a city name.
    Uses OpenStreetMap Nominatim (free, no API key required).
    
    Args:
        city_name: Name of the city
        
    Returns:
        Tuple of (latitude, longitude) or None if not found
    """
    # First try fallback lookup for speed
    city_lower = city_name.lower().strip()
    if city_lower in CITY_COORDINATES:
        return CITY_COORDINATES[city_lower]
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # Use Nominatim (OpenStreetMap) - FREE, no API key needed
            params = {
                "q": city_name,
                "format": "json",
                "limit": 1,
                "addressdetails": 1
            }
            
            headers = {
                "User-Agent": "TravelAgentApp/1.0"  # Required by Nominatim
            }
            
            response = await client.get(NOMINATIM_API_URL, params=params, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if data and len(data) > 0:
                    location = data[0]
                    lat = float(location.get("lat", 0))
                    lon = float(location.get("lon", 0))
                    if lat != 0 and lon != 0:
                        # Rate limiting: Nominatim requires max 1 request per second
                        time.sleep(1)
                        return (lat, lon)
                    
    except Exception as e:
        print(f"Geocoding API error: {e}")
    
    return None


async def get_location_info(city_name: str) -> Optional[Dict[str, Any]]:
    """
    Get detailed location information including coordinates.
    Uses OpenStreetMap Nominatim (free, no API key required).
    
    Args:
        city_name: Name of the city
        
    Returns:
        Dictionary with location information or None
    """
    # First try fallback lookup for speed
    city_lower = city_name.lower().strip()
    if city_lower in CITY_COORDINATES:
        coords = CITY_COORDINATES[city_lower]
        return {
            "name": city_name,
            "latitude": coords[0],
            "longitude": coords[1],
            "full_name": city_name
        }
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # Use Nominatim (OpenStreetMap) - FREE, no API key needed
            params = {
                "q": city_name,
                "format": "json",
                "limit": 1,
                "addressdetails": 1
            }
            
            headers = {
                "User-Agent": "TravelAgentApp/1.0"  # Required by Nominatim
            }
            
            response = await client.get(NOMINATIM_API_URL, params=params, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if data and len(data) > 0:
                    location = data[0]
                    address = location.get("address", {})
                    
                    return {
                        "name": location.get("name", city_name),
                        "country": address.get("country", ""),
                        "state": address.get("state", "") or address.get("region", ""),
                        "latitude": float(location.get("lat", 0)),
                        "longitude": float(location.get("lon", 0)),
                        "full_name": location.get("display_name", city_name)
                    }
                    
    except Exception as e:
        print(f"Geocoding API error: {e}")
    
    return None

