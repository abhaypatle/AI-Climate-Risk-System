import { useState } from "react";
import API from "../services/api";

export default function WeatherCard() {
  const [city, setCity] = useState("Nagpur");
  const [weather, setWeather] = useState(null);

  const fetchWeather = async () => {
    try {
      const response = await API.get(`/weather/${city}`);
      setWeather(response.data);
    } catch (error) {
      console.error(error);
      alert("Weather fetch failed");
    }
  };

  return (
    <div style={{ padding: "20px", border: "1px solid #ddd", marginTop: "20px" }}>
      <h2>Weather Data</h2>

      <input
        value={city}
        onChange={(e) => setCity(e.target.value)}
        placeholder="Enter city"
      />

      <button onClick={fetchWeather}>Get Weather</button>

      {weather && (
        <div>
          <p>City: {weather.city}</p>
          <p>Temperature: {weather.temperature_c}°C</p>
          <p>Humidity: {weather.humidity}%</p>
          <p>Rainfall: {weather.rainfall_mm} mm</p>
          <p>Wind Speed: {weather.wind_speed}</p>
          <p>Source: {weather.source}</p>
        </div>
      )}
    </div>
  );
}