import { useState } from "react";
import API from "../services/api";

export default function SatelliteUpload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select image");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await API.post(
        "/satellite/upload",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert("Upload failed");
    }
  };

  return (
    <div
      style={{
        padding: "20px",
        border: "1px solid #ddd",
        marginTop: "20px",
      }}
    >
      <h2>Satellite Image Analysis</h2>

      <input
        type="file"
        accept="image/*"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br />
      <br />

      <button onClick={handleUpload}>
        Analyze Image
      </button>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <h3>Analysis Result</h3>

          <p>
            Vegetation:
            {" "}
            {result.vegetation_percentage}%
          </p>

          <p>
            Water:
            {" "}
            {result.water_percentage}%
          </p>

          <p>
            Barren Land:
            {" "}
            {result.barren_land_percentage}%
          </p>

          <p>
            Risk Level:
            {" "}
            {result.risk_level}
          </p>
        </div>
      )}
    </div>
  );
}