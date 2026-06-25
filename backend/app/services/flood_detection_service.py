from PIL import Image
import numpy as np


def detect_flood_risk(image_path: str):
    image = Image.open(image_path).convert("RGB")

    arr = np.array(image)

    blue_pixels = (
        (arr[:, :, 2] > arr[:, :, 0])
        & (arr[:, :, 2] > arr[:, :, 1])
    )

    total = arr.shape[0] * arr.shape[1]

    water_percentage = round(
        (blue_pixels.sum() / total) * 100,
        2
    )

    if water_percentage > 50:
        risk = "HIGH"
    elif water_percentage > 25:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "water_percentage": water_percentage,
        "flood_risk": risk
    }