# Weather API & GPS Setup Guide

## Quick Setup (5 minutes)

### Step 1: Get Free API Key

1. Go to: **https://home.openweathermap.org/users/sign_up**
2. Sign up for a **FREE** account (no credit card required)
3. After signing up, go to your API keys section
4. Copy your API key (it looks like: `abc123def456ghi789...`)

### Step 2: Set Up API Key

**Option A: Using PowerShell Script (Easiest)**
```powershell
.\setup_api_key.ps1
```

**Option B: Manual Setup**
1. Create a file named `.env` in the `backend` folder`
2. Add this line:
   ```
   WEATHER_API_KEY=your_actual_api_key_here
   ```
3. Replace `your_actual_api_key_here` with your actual API key

### Step 3: Restart Backend Server

Stop your current server (Ctrl+C) and restart:
```powershell
python backend/run.py
```

## What Works Without API Key

✅ **GPS Coordinates** - Works for 40+ common Indian cities (Bangalore, Mumbai, Delhi, etc.)
✅ **Places Information** - Works for all cities
❌ **Real Weather Data** - Will use mock data

## What Works With API Key

✅ **Real-time Weather Data** - Actual current weather
✅ **GPS Coordinates** - For ANY city worldwide
✅ **Detailed Location Info** - Country, state, full address

## Testing

After setup, try these queries:
- "weather in Bangalore"
- "places to visit in Mumbai"
- "I'm going to Delhi, what's the weather?"

You should see:
- Real weather data (if API key is set)
- GPS coordinates displayed
- Location information

## Troubleshooting

**GPS not showing?**
- Make sure you're querying a city name (e.g., "Bangalore", "Mumbai")
- Check that the location was detected correctly

**Weather still showing mock data?**
- Verify `.env` file exists in `backend` folder
- Check that `WEATHER_API_KEY` is set correctly
- Restart the backend server after adding the key
- Check server logs for API errors

**API Key not working?**
- Make sure there are no extra spaces in the `.env` file
- Verify the API key is correct (copy-paste from OpenWeatherMap)
- Free tier allows 60 calls/minute - if you exceed this, wait a minute

