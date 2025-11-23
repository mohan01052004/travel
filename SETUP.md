# 🚀 Quick Setup Guide

## Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn

## Step-by-Step Setup

### 1. Backend Setup

**IMPORTANT: Run commands from the project root (Travel_agent/), NOT from inside the backend directory!**

```bash
# Make sure you're in the project root directory (Travel_agent/)
# Create virtual environment in backend directory
cd backend
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables (optional but recommended for real weather data)
# Create .env file in backend directory
cd ..
cd backend
# On Windows PowerShell:
echo "WEATHER_API_KEY=your_api_key_here" > .env
# On macOS/Linux:
# echo "WEATHER_API_KEY=your_api_key_here" > .env

# Get a free API key from: https://openweathermap.org/api
# Sign up at: https://home.openweathermap.org/users/sign_up

# Go back to project root
cd ..

# Run the server (from project root!)
# Option 1: Using uvicorn directly
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# Option 2: Using the run script (Windows)
python backend/run.py

# Option 3: Using batch file (Windows)
run_backend.bat
```

Backend will run on `http://localhost:8000`

### 2. Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file (optional, defaults to localhost:8000)
echo "VITE_API_URL=http://localhost:8000" > .env

# Run development server
npm run dev
```

Frontend will run on `http://localhost:5173`

### 3. Test the Application

1. Open `http://localhost:5173` in your browser
2. Try a query like: "I'm going to Bangalore, what's the weather and places?"
3. You should see weather and places information displayed!

## Running Tests

### Backend Tests

```bash
cd backend
pytest
```

### Frontend Linting

```bash
cd frontend
npm run lint
```

## Docker Setup (Alternative)

### Backend with Docker

```bash
cd backend
docker build -t tourism-agent-api .
docker run -p 8000:8000 tourism-agent-api
```

### Docker Compose

```bash
cd backend
docker-compose up
```

## Troubleshooting

### Backend Issues

- **Import errors / ModuleNotFoundError**: 
  - ⚠️ **CRITICAL**: Always run the backend from the project root directory (`Travel_agent/`), NOT from inside the `backend/` folder
  - Use: `uvicorn backend.main:app --reload` from project root
  - Or use: `python backend/run.py` from project root
- **Port already in use**: Change port using `--port 8001` or kill the process using port 8000
- **Relative import errors**: Make sure you're in the project root when running

### Frontend Issues

- **API connection errors**: Check that backend is running and `VITE_API_URL` is correct
- **Module not found**: Run `npm install` again
- **Build errors**: Clear `node_modules` and reinstall

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check API documentation at `http://localhost:8000/docs` when backend is running
- Deploy to production using the deployment guides in README

