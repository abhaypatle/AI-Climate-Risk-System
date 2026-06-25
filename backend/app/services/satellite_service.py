def analyze_satellite_ndvi(ndvi: float) -> dict:
    if ndvi >= 0.6:
        status = "healthy vegetation"
        stress = "low"
    elif ndvi >= 0.35:
        status = "moderate vegetation"
        stress = "medium"
    else:
        status = "poor vegetation"
        stress = "high"

    return {
        "ndvi": ndvi,
        "vegetation_status": status,
        "crop_stress": stress
    }
