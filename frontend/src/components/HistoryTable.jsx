import { useState } from "react";
import API from "../services/api";

export default function HistoryTable() {
  const [history, setHistory] = useState([]);

  const fetchHistory = async () => {
    try {
      const response = await API.get("/history");
      setHistory(response.data);
    } catch (error) {
      console.error(error);
      alert("History fetch failed. Please login first.");
    }
  };

  return (
    <div style={{ padding: "20px", border: "1px solid #ddd", marginTop: "20px" }}>
      <h2>Prediction History</h2>

      <button onClick={fetchHistory}>Load History</button>

      <table border="1" cellPadding="8" style={{ marginTop: "20px", width: "100%" }}>
        <thead>
          <tr>
            <th>Location</th>
            <th>Crop</th>
            <th>Flood</th>
            <th>Drought</th>
            <th>Heatwave</th>
            <th>Overall</th>
            <th>Level</th>
          </tr>
        </thead>

        <tbody>
          {history.map((item) => (
            <tr key={item.id}>
              <td>{item.location}</td>
              <td>{item.crop_type}</td>
              <td>{item.flood_risk}</td>
              <td>{item.drought_risk}</td>
              <td>{item.heatwave_risk}</td>
              <td>{item.overall_risk}</td>
              <td>{item.risk_level}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}