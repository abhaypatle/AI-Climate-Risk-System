import RiskChart from "../components/RiskChart";
import RiskMap from "../components/RiskMap";

import Login from "./Login";
import Register from "./Register";
import PredictionForm from "./PredictionForm";

import WeatherCard from "../components/WeatherCard";
import HistoryTable from "../components/HistoryTable";
import SatelliteUpload from "../components/SatelliteUpload";

export default function Dashboard() {
  const chartData = [
    { name: "Flood", value: 78 },
    { name: "Drought", value: 45 },
    { name: "Heatwave", value: 63 },
    { name: "Crop Risk", value: 52 },
  ];

  return (
    <div
      style={{
        padding: "20px",
        maxWidth: "1200px",
        margin: "auto",
      }}
    >
      <h1>🌍 AI Climate Risk Dashboard</h1>

      <p>
        Flood, Drought, Heatwave, Crop Yield,
        Weather & Satellite Monitoring Platform
      </p>

      <RiskChart data={chartData} />

      <br />

      <RiskMap />

      <hr />

      <Register />

      <hr />

      <Login />

      <hr />

      <PredictionForm />

      <hr />

      <WeatherCard />

      <hr />

      <SatelliteUpload />

      <hr />

      <HistoryTable />
    </div>
  );
}