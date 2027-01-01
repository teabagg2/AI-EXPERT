from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Project folders (this script lives in image_manipulation_project/scripts)
BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / "original_images" / "example.jpg"
OUTPUT_DIR = BASE / "output_images"
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Load the image
image = cv2.imread(str(INPUT))
if image is None:
    raise SystemExit(f"Image not found: {INPUT}")
h, w = image.shape[:2]

# 2. Convert from BGR to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. Display the grayscale image
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")
plt.show()

# 4. Crop rows 100-300 and columns 200-400 (image should be at least 400x300)
if h < 300 or w < 400:
    raise SystemExit("Please use an image at least 400px wide and 300px tall.")
cropped = image[100:300, 200:400]

# 5. Rotate 45 degrees around the centre
M = cv2.getRotationMatrix2D((w // 2, h // 2), 45, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))

# 6. Brighten by 50 (cv2.add stops values going past 255)
brightness = np.ones(image.shape, dtype="uint8") * 50
brightened = cv2.add(image, brightness)

# 7. Save every transformed image
results = {"grayscale": gray, "cropped": cropped,
           "rotated": rotated, "brightened": brightened}
for name, result in results.items():
    cv2.imwrite(str(OUTPUT_DIR / f"{name}.jpg"), result)

# Show the other results (Matplotlib expects RGB)
for name in ("cropped", "rotated", "brightened"):
    plt.imshow(cv2.cvtColor(results[name], cv2.COLOR_BGR2RGB))
    plt.title(f"{name.title()} Image")
    plt.axis("off")
    plt.show()

# 8. Summary of changes
# I converted the image to grayscale and cropped a section to focus on one area.
# I then rotated the original by 45 degrees around its centre, and brightened it
# by adding 50 to every pixel value. Each version was saved to output_images.