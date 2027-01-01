from pathlib import Path
import cv2

# Project folders (this script lives in image_width_annotation_project/scripts)
BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / "original_images" / "example.jpg"
OUTPUT_DIR = BASE / "output_images"
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Load the image
image = cv2.imread(str(INPUT))
if image is None:
    raise SystemExit(f"Image not found: {INPUT}")
height, width = image.shape[:2]

# 2. Bi-directional arrows across the width
y = height // 2
left, right = (0, y), (width - 1, y)
color = (0, 255, 255)  # yellow (BGR)
cv2.arrowedLine(image, left, right, color, 3, tipLength=0.05)  # points right
cv2.arrowedLine(image, right, left, color, 3, tipLength=0.05)  # points left

# 3. Width label, centred on the midpoint of the arrows
label = f"Width: {width}px"
font = cv2.FONT_HERSHEY_SIMPLEX
scale = max(0.5, width / 1000)
(text_w, text_h), _ = cv2.getTextSize(label, font, scale, 2)
position = ((width - text_w) // 2, y - 15)
cv2.putText(image, label, position, font, scale, (0, 0, 0), 5, cv2.LINE_AA)  # outline
cv2.putText(image, label, position, font, scale, color, 2, cv2.LINE_AA)

# 4. Save and show the result
cv2.imwrite(str(OUTPUT_DIR / "width_annotated.jpg"), image)
cv2.imshow("Width Annotation", image)
cv2.waitKey(0)
cv2.destroyAllWindows()