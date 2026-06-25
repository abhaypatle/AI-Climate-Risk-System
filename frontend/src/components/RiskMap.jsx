import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

export default function RiskMap() {
  return (
    <MapContainer
      center={[21.1458, 79.0882]}
      zoom={6}
      style={{ height: "400px", width: "100%" }}
    >
      <TileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />

      <Marker position={[21.1458, 79.0882]}>
        <Popup>Nagpur Climate Risk Zone</Popup>
      </Marker>
    </MapContainer>
  );
}