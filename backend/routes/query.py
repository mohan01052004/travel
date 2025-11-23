"""
Query routes for travel agent API.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import re
from backend.services.weather_service import get_weather_by_city
from backend.services.geocoding_service import get_location_info, get_coordinates
from backend.services.places_service import get_places_by_location
from backend.services.places_service import get_places_by_location

router = APIRouter(prefix="/api", tags=["query"])


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    query: str
    response: Dict[str, Any]
    location: Optional[str] = None
    weather: Optional[Dict[str, Any]] = None
    places: Optional[list[Dict[str, Any]]] = None


def extract_location(query: str) -> Optional[str]:
    """Extract location from query."""
    # Known cities to look for (case-insensitive)
    known_cities = ["bangalore", "banglore", "bengaluru", "mumbai", "bombay", "delhi", 
                    "kolkata", "chennai", "hyderabad", "pune", "ahmedabad", "jaipur"]
    
    query_lower = query.lower()
    
    # First, try to find known cities
    for city in known_cities:
        if city in query_lower:
            # Return properly capitalized version
            city_map = {
                "banglore": "Bangalore",
                "bengaluru": "Bangalore",
                "bombay": "Mumbai",
            }
            return city_map.get(city, city.capitalize())
    
    # Common patterns for location extraction
    patterns = [
        r"(?:going to|visiting|in|at|from)\s+([A-Za-z][a-zA-Z\s]+?)(?:\s|,|$|\?)",
        r"([A-Za-z][a-zA-Z\s]+?)(?:\s+weather|\s+places|\s+to visit)",
        r"places?\s+to\s+visit\s+in\s+([A-Za-z][a-zA-Z\s]+?)(?:\s|,|$|\?)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, query, re.IGNORECASE)
        if match:
            location = match.group(1).strip()
            # Clean up common words
            location = re.sub(r'\b(?:the|a|an|what|where|is|are|to|visit|visiting)\b', '', location, flags=re.IGNORECASE).strip()
            if location and len(location) > 2:
                # Capitalize first letter
                return location.capitalize()
    
    # Try to find capitalized words (likely city names)
    words = query.split()
    for i, word in enumerate(words):
        if (word[0].isupper() or len(word) > 4) and len(word) > 3:
            # Check if it's a known city or location
            if i < len(words) - 1:
                potential_location = f"{word} {words[i+1]}" if words[i+1][0].isupper() else word
                return potential_location
            return word.capitalize()
    
    return None


# Removed - now using weather_service


def get_places_info(location: str) -> list[Dict[str, Any]]:
    """Get places to visit for a location (mock data for now)."""
    # In a real implementation, this would call a places API
    default_places = [
        {"name": "City Center", "type": "Attraction", "description": "Main city area"},
        {"name": "Local Museum", "type": "Museum", "description": "Historical museum"},
        {"name": "Park", "type": "Park", "description": "Beautiful park for relaxation"},
    ]
    
    # Location-specific places
    location_places = {
        "bangalore": [
            {"name": "Lalbagh Botanical Garden", "type": "Garden", "description": "Famous botanical garden"},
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
    
    location_lower = location.lower().strip()
    
    # Handle common misspellings
    location_mapping = {
        "banglore": "bangalore",
        "bengaluru": "bangalore",
        "bombay": "mumbai",
    }
    location_lower = location_mapping.get(location_lower, location_lower)
    
    return location_places.get(location_lower, default_places)


@router.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """
    Process a travel-related query and return relevant information.
    """
    try:
        query = request.query.strip()
        if not query:
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        # Extract location from query
        location = extract_location(query)
        
        # Normalize location name (handle common misspellings)
        if location:
            location_mapping = {
                "banglore": "Bangalore",
                "bengaluru": "Bangalore",
                "bombay": "Mumbai",
            }
            location_lower = location.lower().strip()
            if location_lower in location_mapping:
                location = location_mapping[location_lower]
        
        # Get GPS coordinates and location info
        location_info = None
        coordinates = None
        if location:
            location_info = await get_location_info(location)
            coordinates = await get_coordinates(location)
            # Use the full location name from geocoding if available
            if location_info:
                location = location_info.get("full_name", location)
        
        response_data: Dict[str, Any] = {
            "message": f"Here's information about {location}" if location else f"Processing your query: {query}",
        }
        
        # Add GPS coordinates if available
        if coordinates:
            response_data["coordinates"] = {
                "latitude": coordinates[0],
                "longitude": coordinates[1]
            }
        
        weather = None
        places = None
        
        # Check if query is about weather
        if any(word in query.lower() for word in ["weather", "temperature", "climate", "rain", "sunny"]):
            if location:
                weather = await get_weather_by_city(location)
                if weather:
                    response_data["weather"] = weather
            else:
                response_data["message"] = "Please specify a location for weather information."
        
        # Check if query is about places
        if any(word in query.lower() for word in ["places", "visit", "attractions", "sightseeing", "tourist", "things to do"]):
            if location:
                places = await get_places_by_location(location)
                response_data["places"] = places
            else:
                response_data["message"] = "Please specify a location for places information."
        
        # If no specific intent detected, provide general response
        if not weather and not places:
            if location:
                # Provide both weather and places if location is found
                weather = await get_weather_by_city(location)
                places = await get_places_by_location(location)
                if weather:
                    response_data["weather"] = weather
                if places:
                    response_data["places"] = places
                response_data["message"] = f"Here's information about {location}:"
            else:
                response_data["message"] = "I can help you with weather and places information. Please mention a location in your query."
        
        # Always try to get weather if location is available and weather not already fetched
        if location and not weather:
            weather = await get_weather_by_city(location)
            if weather:
                response_data["weather"] = weather
        
        # Always try to get places if location is available and places not already fetched
        if location and not places:
            places = await get_places_by_location(location)
            if places:
                response_data["places"] = places
        
        return QueryResponse(
            query=query,
            response=response_data,
            location=location,
            weather=weather,
            places=places
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

