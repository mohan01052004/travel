"""
Places service for getting recommended places to visit.
Uses OpenStreetMap Nominatim API (free, no API key required).
"""
import httpx
from typing import List, Dict, Any, Optional
import time

# OpenStreetMap Nominatim API - FREE, no API key needed
NOMINATIM_SEARCH_URL = "https://nominatim.openstreetmap.org/search"


async def get_places_by_location(location: str, limit: int = 10) -> List[Dict[str, Any]]:
    """
    Get recommended places to visit for a location.
    Uses OpenStreetMap to find tourist attractions, monuments, etc.
    
    Args:
        location: Name of the city/location
        limit: Maximum number of places to return
        
    Returns:
        List of places with name, type, and description
    """
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            # Search for tourist attractions and places of interest
            params = {
                "q": f"{location} tourist attractions",
                "format": "json",
                "limit": limit,
                "addressdetails": 1,
                "extratags": 1
            }
            
            headers = {
                "User-Agent": "TravelAgentApp/1.0"  # Required by Nominatim
            }
            
            response = await client.get(NOMINATIM_SEARCH_URL, params=params, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                places = []
                
                for item in data[:limit]:
                    place_type = "Attraction"
                    name = item.get("name", item.get("display_name", "Unknown"))
                    
                    # Determine place type from tags or name
                    extratags = item.get("extratags", {})
                    if extratags.get("tourism") == "museum":
                        place_type = "Museum"
                    elif extratags.get("tourism") == "attraction":
                        place_type = "Attraction"
                    elif extratags.get("historic"):
                        place_type = "Historic Site"
                    elif extratags.get("amenity") == "place_of_worship":
                        place_type = "Temple/Church"
                    elif "park" in name.lower() or extratags.get("leisure") == "park":
                        place_type = "Park"
                    elif "palace" in name.lower():
                        place_type = "Palace"
                    elif "fort" in name.lower():
                        place_type = "Fort"
                    elif "temple" in name.lower():
                        place_type = "Temple"
                    
                    address = item.get("address", {})
                    description = f"{address.get('city', '')} {address.get('state', '')}".strip()
                    if not description:
                        description = item.get("display_name", "").split(",")[0] if item.get("display_name") else "Popular attraction"
                    
                    places.append({
                        "name": name,
                        "type": place_type,
                        "description": description or "Popular tourist destination",
                        "latitude": float(item.get("lat", 0)),
                        "longitude": float(item.get("lon", 0))
                    })
                
                # Rate limiting: Nominatim requires max 1 request per second
                time.sleep(1)
                
                if places:
                    return places
                    
    except Exception as e:
        print(f"Places API error: {e}")
    
    # Fallback to hardcoded places if API fails
    return get_fallback_places(location)


def get_fallback_places(location: str) -> List[Dict[str, Any]]:
    """Fallback places if API fails."""
    location_lower = location.lower().strip()
    
    location_places = {
        "bangalore": [
            {"name": "Lalbagh Botanical Garden", "type": "Garden", "description": "Famous botanical garden with rare plants"},
            {"name": "Cubbon Park", "type": "Park", "description": "Historic park in the heart of the city"},
            {"name": "Bangalore Palace", "type": "Palace", "description": "Tudor-style palace"},
            {"name": "ISKCON Temple", "type": "Temple", "description": "Beautiful Krishna temple"},
            {"name": "Vidhana Soudha", "type": "Government Building", "description": "Seat of the state legislature"},
        ],
        "mumbai": [
            {"name": "Gateway of India", "type": "Monument", "description": "Historic arch monument"},
            {"name": "Marine Drive", "type": "Promenade", "description": "Famous waterfront promenade"},
            {"name": "Elephanta Caves", "type": "Cave", "description": "Ancient rock-cut cave temples"},
        ],
        "delhi": [
            {"name": "Red Fort", "type": "Fort", "description": "Historic Mughal fort"},
            {"name": "India Gate", "type": "Monument", "description": "War memorial arch"},
            {"name": "Qutub Minar", "type": "Minaret", "description": "Tallest brick minaret"},
        ],
    }
    
    return location_places.get(location_lower, [
        {"name": "City Center", "type": "Attraction", "description": "Main city area"},
        {"name": "Local Museum", "type": "Museum", "description": "Historical museum"},
        {"name": "Central Park", "type": "Park", "description": "Beautiful park for relaxation"},
    ])

