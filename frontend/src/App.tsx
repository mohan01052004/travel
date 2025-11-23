import { useState } from 'react'
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(false)
  const [response, setResponse] = useState<any>(null)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResponse(null)

    try {
      const res = await axios.post(`${API_URL}/api/query`, { query })
      setResponse(res.data)
    } catch (err: any) {
      if (err.response) {
        // Server responded with error
        setError(err.response?.data?.detail || err.response?.data?.message || 'Server error occurred')
      } else if (err.request) {
        // Request made but no response
        setError('Unable to connect to server. Make sure the backend is running on ' + API_URL)
      } else {
        // Error setting up request
        setError(err.message || 'An error occurred')
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-4xl mx-auto">
          <h1 className="text-4xl font-bold text-center text-gray-800 mb-2">
            🌍 Travel Agent
          </h1>
          <p className="text-center text-gray-600 mb-8">
            Ask me about weather, places, and travel information!
          </p>

          <form onSubmit={handleSubmit} className="mb-8">
            <div className="flex gap-2">
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="e.g., I'm going to Bangalore, what's the weather and places?"
                className="flex-1 px-4 py-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-indigo-500"
                disabled={loading}
              />
              <button
                type="submit"
                disabled={loading || !query.trim()}
                className="px-6 py-3 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
              >
                {loading ? 'Searching...' : 'Search'}
              </button>
            </div>
          </form>

          {error && (
            <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-4">
              {error}
            </div>
          )}

          {response && (
            <div className="bg-white rounded-lg shadow-lg p-6 space-y-6">
              {response.location && (
                <div className="border-b pb-4">
                  <h2 className="text-2xl font-semibold text-gray-800 mb-2">
                    📍 {response.location}
                  </h2>
                  {response.response?.coordinates && (
                    <div className="mt-2 text-sm text-gray-600">
                      <span className="font-semibold">GPS:</span> {response.response.coordinates.latitude.toFixed(4)}, {response.response.coordinates.longitude.toFixed(4)}
                    </div>
                  )}
                  <p className="text-gray-600 mt-2">{response.response?.message}</p>
                </div>
              )}

              {response.weather && (
                <div className="bg-blue-50 rounded-lg p-4">
                  <h3 className="text-xl font-semibold text-gray-800 mb-3 flex items-center gap-2">
                    🌤️ Weather Information
                  </h3>
                  <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                    <div>
                      <p className="text-sm text-gray-600">Temperature</p>
                      <p className="text-lg font-semibold text-gray-800">{response.weather.temperature}</p>
                    </div>
                    <div>
                      <p className="text-sm text-gray-600">Condition</p>
                      <p className="text-lg font-semibold text-gray-800">{response.weather.condition}</p>
                    </div>
                    <div>
                      <p className="text-sm text-gray-600">Humidity</p>
                      <p className="text-lg font-semibold text-gray-800">{response.weather.humidity}</p>
                    </div>
                    <div>
                      <p className="text-sm text-gray-600">Wind</p>
                      <p className="text-lg font-semibold text-gray-800">{response.weather.wind_speed || response.weather.wind}</p>
                    </div>
                    {response.weather.pressure && (
                      <div>
                        <p className="text-sm text-gray-600">Pressure</p>
                        <p className="text-lg font-semibold text-gray-800">{response.weather.pressure}</p>
                      </div>
                    )}
                    {response.weather.visibility && (
                      <div>
                        <p className="text-sm text-gray-600">Visibility</p>
                        <p className="text-lg font-semibold text-gray-800">{response.weather.visibility}</p>
                      </div>
                    )}
                  </div>
                  {response.weather.note && (
                    <p className="text-xs text-gray-500 mt-3 italic">{response.weather.note}</p>
                  )}
                  {response.weather.source && response.weather.source === "OpenWeatherMap" && (
                    <p className="text-xs text-green-600 mt-2">✓ Real-time weather data</p>
                  )}
                </div>
              )}

              {response.places && response.places.length > 0 && (
                <div>
                  <h3 className="text-xl font-semibold text-gray-800 mb-4 flex items-center gap-2">
                    🏛️ Places to Visit
                  </h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {response.places.map((place: any, index: number) => (
                      <div key={index} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
                        <div className="flex items-start justify-between mb-2">
                          <h4 className="text-lg font-semibold text-gray-800">{place.name}</h4>
                          <span className="text-xs bg-indigo-100 text-indigo-800 px-2 py-1 rounded">
                            {place.type}
                          </span>
                        </div>
                        <p className="text-gray-600 text-sm mb-2">{place.description}</p>
                        {place.latitude && place.longitude && (
                          <p className="text-xs text-gray-500">
                            📍 GPS: {place.latitude.toFixed(4)}, {place.longitude.toFixed(4)}
                          </p>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {!response.weather && !response.places && (
                <div className="text-center py-8">
                  <p className="text-gray-600">{response.response?.message || 'No information available'}</p>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default App

