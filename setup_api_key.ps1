# Script to set up Weather API Key
# Get your free API key from: https://openweathermap.org/api

Write-Host "Setting up Weather API Key..." -ForegroundColor Cyan
Write-Host ""
Write-Host "To get a FREE API key:" -ForegroundColor Yellow
Write-Host "1. Go to: https://home.openweathermap.org/users/sign_up" -ForegroundColor White
Write-Host "2. Sign up for a free account" -ForegroundColor White
Write-Host "3. Get your API key from the dashboard" -ForegroundColor White
Write-Host ""

$apiKey = Read-Host "Enter your OpenWeatherMap API key (or press Enter to skip)"

if ($apiKey) {
    $envFile = "backend\.env"
    Set-Content -Path $envFile -Value "WEATHER_API_KEY=$apiKey"
    Write-Host ""
    Write-Host "✓ API key saved to backend\.env" -ForegroundColor Green
    Write-Host ""
    Write-Host "Restart your backend server for the changes to take effect!" -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "Skipped. The app will use mock weather data." -ForegroundColor Yellow
    Write-Host "GPS coordinates will still work for common cities." -ForegroundColor Yellow
}

