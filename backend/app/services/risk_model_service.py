class ClimateRiskModel:
    def _scale(self, value: float, min_v: float, max_v: float) -> float:
        return max(0.0, min(1.0, (value - min_v) / (max_v - min_v)))

    def predict(self, data):
        rainfall = self._scale(data.rainfall_mm, 0, 220)
        temp = self._scale(data.temperature_c, 18, 48)
        humidity = self._scale(data.humidity, 0, 100)
        soil = self._scale(data.soil_moisture, 0, 100)
        wind = self._scale(data.wind_speed, 0, 80)
        river = self._scale(data.river_level_m, 0, 8)
        vegetation_stress = 1 - ((data.ndvi + 1) / 2)

        flood = rainfall * 38 + soil * 20 + humidity * 10 + river * 25 + wind * 7
        drought = temp * 30 + (1 - soil) * 32 + vegetation_stress * 25 + (1 - humidity) * 13
        heatwave = temp * 72 + (1 - humidity) * 18 + wind * 10
        crop_yield = drought * 0.34 + heatwave * 0.22 + flood * 0.18 + vegetation_stress * 100 * 0.26
        overall = flood * 0.30 + drought * 0.25 + heatwave * 0.20 + crop_yield * 0.25

        return {
            "flood_risk": round(min(flood, 100), 2),
            "drought_risk": round(min(drought, 100), 2),
            "heatwave_risk": round(min(heatwave, 100), 2),
            "crop_yield_risk": round(min(crop_yield, 100), 2),
            "overall_risk": round(min(overall, 100), 2),
            "explanation": {
                "rainfall_impact": round(rainfall * 100, 2),
                "temperature_impact": round(temp * 100, 2),
                "humidity_impact": round(humidity * 100, 2),
                "soil_moisture_impact": round(soil * 100, 2),
                "river_level_impact": round(river * 100, 2),
                "vegetation_stress": round(vegetation_stress * 100, 2)
            }
        }

model = ClimateRiskModel()
