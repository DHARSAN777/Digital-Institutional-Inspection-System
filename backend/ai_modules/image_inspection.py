
import cv2
import numpy as np

def inspect_image(image_bytes):
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(5,5),0)

    edges = cv2.Canny(blur,50,150)

    score = edges.mean()

    status = "Good Infrastructure" if score < 20 else "Needs Maintenance"

    return {
        "inspection_score": float(score),
        "status": status
    }
