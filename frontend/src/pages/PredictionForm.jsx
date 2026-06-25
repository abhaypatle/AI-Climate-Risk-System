import { useState } from "react";
import API from "../services/api";

export default function PredictionForm() {
  const [form, setForm] = useState({
    location: "Nagpur",
    crop_type: "cotton",
    rainfall_mm: 100,
    temperature_c: 32,
    humidity: 70,
    soil_moisture: 60,
    ndvi: 0.6,
  });

  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handlePredict = async (e) => {
    e.preventDefault();

    try {
      const response = await API.post(
        "/predict",
        {
          ...form,
          rainfall_mm: Number(form.rainfall_mm),
          temperature_c: Number(form.temperature_c),
          humidity: Number(form.humidity),
          soil_moisture: Number(form.soil_moisture),
          ndvi: Number(form.ndvi),
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert("Prediction failed");
    }
  };

  return (
    <div
      style={{
        padding: "20px",
        border: "1px solid #ddd",
        borderRadius: "10px",
        marginTop: "20px",
      }}
    >
      <h2>Climate Risk Prediction</h2>

      <form onSubmit={handlePredict}>
        <input
          name="location"
          placeholder="Location"
          value={form.location}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="crop_type"
          placeholder="Crop"
          value={form.crop_type}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="rainfall_mm"
          type="number"
          placeholder="Rainfall"
          value={form.rainfall_mm}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="temperature_c"
          type="number"
          placeholder="Temperature"
          value={form.temperature_c}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="humidity"
          type="number"
          placeholder="Humidity"
          value={form.humidity}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="soil_moisture"
          type="number"
          placeholder="Soil Moisture"
          value={form.soil_moisture}
          onChange={handleChange}
        />

        <br /><br />

        <input
          name="ndvi"
          type="number"
          step="0.01"
          placeholder="NDVI"
          value={form.ndvi}
          onChange={handleChange}
        />

        <br /><br />

        <button type="submit">
          Predict Risk
        </button>
      </form>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <h3>Prediction Result</h3>

          <p>Flood Risk: {result.flood_risk}%</p>
          <p>Drought Risk: {result.drought_risk}%</p>
          <p>Heatwave Risk: {result.heatwave_risk}%</p>
          <p>Crop Yield Risk: {result.crop_yield_risk}%</p>
          <p>Overall Risk: {result.overall_risk}%</p>
          <p>Risk Level: {result.risk_level}</p>
        </div>
      )}
    </div>
  );
}