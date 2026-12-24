import os
import cv2

# Look for the image in the same folder as this script
folder = os.path.dirname(os.path.abspath(__file__))
image = cv2.imread(os.path.join(folder, "input_image.jpg"))

if image is None:
    print("Error: 'input_image.jpg' was not found or could not be opened.")
    raise SystemExit

print("Image loaded successfully", image.shape)

sizes = {
    "small": (200, 200),
    "medium": (400, 400),
    "large": (600, 600),
}

for label, size in sizes.items():
    resized = cv2.resize(image, size)
    filename = f"input_image_{label}.jpg"

    if cv2.imwrite(os.path.join(folder, filename), resized):
        print(f"Saved {filename} ({size[0]}x{size[1]})")
    else:
        print(f"Could not save {filename}")

    cv2.imshow(f"{label.title()} Image", resized)

print("Click an image window, then press any key to exit.")
cv2.waitKey(0)
cv2.destroyAllWindows()