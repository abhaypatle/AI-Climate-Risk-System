from PIL import Image
import numpy as np


def analyze_satellite_image(image_path: str):
    image = Image.open(image_path).convert("RGB")

    arr = np.array(image)

    green_pixels = (
        (arr[:, :, 1] > arr[:, :, 0])
        & (arr[:, :, 1] > arr[:, :, 2])
    )

    blue_pixels = (
        (arr[:, :, 2] > arr[:, :, 0])
        & (arr[:, :, 2] > arr[:, :, 1])
    )

    total_pixels = arr.shape[0] * arr.shape[1]

    vegetation_pct = round(
        (green_pixels.sum() / total_pixels) * 100,
        2
    )

    water_pct = round(
        (blue_pixels.sum() / total_pixels) * 100,
        2
    )

    barren_pct = round(
        100 - vegetation_pct - water_pct,
        2
    )

    if vegetation_pct < 20:
        risk = "HIGH"
    elif vegetation_pct < 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "image_name": image_path,
        "vegetation_percentage": vegetation_pct,
        "water_percentage": water_pct,
        "barren_land_percentage": barren_pct,
        "risk_level": risk,
    }